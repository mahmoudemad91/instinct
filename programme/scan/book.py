from collections import Counter
from pathlib import Path
import json
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.page import PageMargins

j=json.loads((Path(__file__).resolve().parents[1] / 'scan' / 'results.json').read_text())
rows=j['records']; src=j['sources']; symbols=[s['instrument'] for s in src]
measured=[x for x in rows if x['gross_bps'] is not None]
counts=Counter(r['screen'] for r in rows)
assert counts=={'Cost-screened out':117,'Not measurable':78}
INK='251F21'; SUB='585254'; TEAL='286258'; RULE='EAE9EA'; SAND='F4EFEC'; MINT='EAF3EF'; WHITE='FFFFFF'
FAMILY='Calibri'; DISPLAY='Cambria'; fmt2='0.00'; fmt4='0.0000'; fmt0='#,##0'; fmtRatio='0.0000"×"'
W=Workbook(); overview=W.active; overview.title='Overview'
W.properties.title='Intraday spread screen'; W.properties.description='Fixed-rule scan of XAUUSD, EURUSD and GBPUSD, December 17, 2026.'

def base(sh,widths,title,desc):
    sh.sheet_view.showGridLines=False
    sh.sheet_view.zoomScale=95
    sh.print_options.horizontalCentered=True
    sh.page_setup.orientation='landscape'; sh.page_setup.paperSize=sh.PAPERSIZE_A4
    sh.sheet_properties.pageSetUpPr.fitToPage=True; sh.page_setup.fitToWidth=1; sh.page_setup.fitToHeight=0
    sh.page_margins=PageMargins(left=.24,right=.24,top=.28,bottom=.31,header=.12,footer=.14)
    sh.oddFooter.left.text='Intraday spread screen'; sh.oddFooter.left.size=8
    sh.oddFooter.right.text='&P / &N'; sh.oddFooter.right.size=8
    n=len(widths)
    for i,w in enumerate(widths,1): sh.column_dimensions[get_column_letter(i)].width=w
    band(sh,1,n,title,31,title=True); band(sh,2,n,desc,31)
    sh.row_dimensions[3].height=9

def band(sh,r,n,text,height=30,title=False,background=WHITE,bold=False):
    sh.merge_cells(start_row=r,start_column=1,end_row=r,end_column=n)
    c=sh.cell(r,1,text); c.font=Font(name=DISPLAY if title else FAMILY,size=24 if title else 12,color=INK if title or bold else SUB,bold=bold)
    c.fill=PatternFill('solid',fgColor=background); c.alignment=Alignment(vertical='center',wrap_text=True,indent=1)
    sh.row_dimensions[r].height=height

def table(sh,r0,headers,values,formats=None):
    for col,item in enumerate(headers,1):
        c=sh.cell(r0,col,item); c.fill=PatternFill('solid',fgColor=SAND); c.font=Font(name=FAMILY,color=INK,bold=True,size=11)
        c.alignment=Alignment(vertical='center',wrap_text=True,indent=1)
    sh.row_dimensions[r0].height=25
    for i,row in enumerate(values,r0+1):
        for k,v in enumerate(row,1):
            c=sh.cell(i,k,v)
            c.fill=PatternFill('solid',fgColor=WHITE if i%2 else 'FAF9F8')
            muted='Not measurable' in row
            c.font=Font(name=FAMILY,size=11,bold=k==1,color=SUB if muted or v is None else INK)
            c.alignment=Alignment(horizontal='right' if isinstance(v,(int,float)) else 'left',vertical='center',indent=1)
            if formats and k in formats and v is not None: c.number_format=formats[k]
        sh.row_dimensions[i].height=19

base(overview,[14,11,22,12,15,15,13,14,13,23], '0 of 117 cells cleared', 'No tested rule even covered one round-trip cost. No cell qualified for the half-sample test or a net expectancy follow-up.')
leaders=[]
for sym in symbols:
    for h in (1,3,5,15,30):
        picks=[r for r in measured if r['instrument']==sym and r['hold_min']==h]
        if not picks:
            leaders.append((sym,h,None,None,None,None,None,None,None,'Not measurable'))
            continue
        r=max(picks,key=lambda r:r['gross_to_cost'])
        leaders.append((sym,h,r['family'],r['k_bars'],r['trades'],r['trades_day'],r['gross_bps'],r['cost_bps'],r['gross_to_cost'],r['screen']))
band(overview,4,10,'Best gross/cost ratio at each hold',25,bold=True)
table(overview,5,['Instrument','Hold\n(min)','Family','Lookback\n(bars)','Signals','Signals/day','Gross (bp)','Cost (bp)','Gross / cost','2× cost screen'],leaders,{5:fmt0,6:fmt2,7:fmt4,8:fmt4,9:fmtRatio})
band(overview,22,10,'The full grid is split across the three instrument tabs. The FX files are M15, so 1-, 3- and 5-minute holds are not measurable. No shorter bars were interpolated.',32,background=SAND)
band(overview,23,10,'Signals/day counts overlapping historical signals per date that had bars. These are not independent observations or an executable trade count. No initial stop or per-trade risk was defined, so no R results are reported.',35)
overview.freeze_panes='C6'; overview.print_area='A1:J23'; overview.page_setup.fitToHeight=1

headers=['Family','Lookback\n(bars)','Lookback\n(min)','Hold\n(min)','Signals','Signals/day','Gross (bp)','Cost (bp)','Gross / cost','2× cost screen','Net (bp)']
keys=['family','k_bars','lookback_min','hold_min','trades','trades_day','gross_bps','cost_bps','gross_to_cost','screen','net_bps']
for sym in symbols:
    sh=W.create_sheet(sym); s=next(t for t in src if t['instrument']==sym); rr=[r for r in rows if r['instrument']==sym]
    tested=sum(r['trades'] is not None for r in rr)
    base(sh,[21,13,13,11,13,14,13,13,13,23,12],f'{sym} cost screen',f'{tested} measurable cells, {len(rr)-tested} not measurable. Round trip: {s["round_trip"]}. {s["bar_minutes"]}-minute bars, {s["clock"]}.')
    table(sh,4,headers,[tuple(r[k] for k in keys) for r in rr],{5:fmt0,6:fmt2,7:fmt4,8:fmt4,9:fmtRatio,11:fmt4})
    sh.freeze_panes='E5'; sh.auto_filter.ref=f'A4:K{sh.max_row}'; sh.print_title_rows='1:4'; sh.print_area=f'A1:K{sh.max_row}'
    for i,r in enumerate(rr,5):
        if i>5 and r['family']!=rr[i-6]['family']:
            for c in sh[i]: c.border=Border(top=Side(style='thin',color='BFB9B5'))

sh=W.create_sheet('Method & data')
base(sh,[15,22,27,27,15,15,15,16], 'How the screen was run', 'December 17, 2026. Analysis uses the three supplied parquet exports and the supplied all-in round-trip costs.')
table(sh,4,['Instrument','Clock','First bar','Last bar','Raw bars','Duplicates','Used bars','Dates with bars'],[(s['instrument'],'Broker EET/EEST' if s['instrument']=='XAUUSD' else 'UTC',s['first'],s['last'],s['raw_bars'],s['duplicate_rows'],s['bars'],s['recorded_days']) for s in src],{5:fmt0,6:fmt0,7:fmt0,8:fmt0})
notes=[
('Signal','Use closed bars only. Momentum takes the sign of the close-to-close move over k bars. Mean reversion reverses the sign. Breakout takes a strict high above or low below the preceding k completed bars. Flat returns and bars breaking both sides are skipped.'),
('Hold and fills','Enter at the next bar open; exit at the open exactly 1, 3, 5, 15 or 30 minutes later. Require uninterrupted timestamps from the oldest lookback bar through exit. No stop, target, time-of-day filter or interpolation. The bar-open fills are a historical modeling convention, not executable quotes.'),
('Cost and screen','Per-signal gross is signed entry-to-exit price change divided by entry price, in basis points. Convert fixed round-trip costs to bp the same way and average across entries, so average costs vary slightly by cell. Costs: XAUUSD $0.66, EURUSD 0.7 pip, GBPUSD 1.0 pip. Screen requires mean gross / mean cost ≥ 2.'),
('Frequency','Count every qualifying signal, including overlapping holds. Divide by the number of distinct dates with bars in the instrument clock, including partial dates. Overlapping windows are dependent; the counts cannot be plugged into an independent-trade sample-size formula.'),
('Half-sample and R','No cell qualified for a follow-up. For a qualifying cell the design would split at the midpoint of deduplicated bars, with no crossing windows. Net bp is blank for cells that failed the cost screen. Without a stop or risk budget per trade, an R target is not comparable to this scan.'),
('Data quality','Gold timestamps are broker EET/EEST wall time despite the file’s UTC label. The label was ignored; no timezone conversion or session filters were used. Gold had 294,523 exact duplicates with identical OHLC and volume, removed before the scan. FX is UTC. No volume or file spread fields were used.'),
('Inputs','XAUUSD_M1_slim_2025_2026-cb6c10e0.parquet; EURUSD_M15-7cab67da.parquet; GBPUSD_M15-81e67d8c.parquet. Only the specified instruments, rule families and holds are in scope.')]
for i,(label,text) in enumerate(notes,9):
    c=sh.cell(i,1,label); c.font=Font(name=FAMILY,size=12,bold=True,color=INK); c.alignment=Alignment(wrap_text=True,vertical='center',indent=1); c.fill=PatternFill('solid',fgColor=SAND)
    sh.merge_cells(start_row=i,start_column=2,end_row=i,end_column=8)
    c=sh.cell(i,2,text); c.font=Font(name=FAMILY,size=12,color=SUB); c.alignment=Alignment(wrap_text=True,vertical='center',indent=1); sh.row_dimensions[i].height=47
sh.print_area='A1:H15'; sh.page_setup.fitToHeight=1
out=Path(__file__).resolve().with_name('Intraday spread screen.xlsx'); W.save(out)
v=load_workbook(out,data_only=True)
assert len(v.sheetnames)==5
for sym in symbols:
    got=list(v[sym].values)[4:]
    want=[tuple(r[k] for k in keys) for r in rows if r['instrument']==sym]
    assert len(got)==len(want)==65
    for q,w in zip(got,want):
        for a,b in zip(q,w):
            assert abs(a-b)<1e-9 if isinstance(b,float) else a==b
print(out,out.stat().st_size)
