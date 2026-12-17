//+------------------------------------------------------------------+
//|                                                 MondayLongEA.mq5 |
//|          Long-only weekly EURUSD strategy, one trade per week    |
//|          https://github.com/mahmoudemad91/instinct               |
//+------------------------------------------------------------------+
#property copyright "mahmoudemad91"
#property link      "https://github.com/mahmoudemad91/instinct"
#property version   "1.00"
#property description "One long per week at the first tick of the new trading week,"
#property description "30 pip stop, 30 pip target, Friday-session-end time exit, 1% risk."

#include <Trade/Trade.mqh>

//--- how the weekly entry is triggered
enum ENUM_ENTRY_MODE
  {
   ENTRY_FIRST_TICK   = 0, // First tick of the new trading week
   ENTRY_MONDAY_CLOSE = 1  // Close of the Monday daily bar
  };

//--- how an open trade without a level hit is closed
enum ENUM_EXIT_MODE
  {
   EXIT_FRIDAY_CLOSE = 0, // Friday session end
   EXIT_FIXED_BARS   = 1  // Fixed number of daily bars
  };

//+------------------------------------------------------------------+
//| Inputs                                                           |
//+------------------------------------------------------------------+
// Entry mode: first tick of the new week, or the close of the Monday bar.
input ENUM_ENTRY_MODE InpEntryMode          = ENTRY_FIRST_TICK;   // Entry mode
// Exit mode: Friday session end, or a fixed number of daily bars.
input ENUM_EXIT_MODE  InpExitMode           = EXIT_FRIDAY_CLOSE;  // Exit mode
// Number of daily bars to hold; used only when exit mode is "fixed daily bars".
input int             InpBarsToHold         = 4;                  // Bars to hold (fixed-bars exit only)
// Stop loss distance in pips (pip = 0.00010 on a 4/5-digit EURUSD feed).
input double          InpStopPips           = 30.0;               // Stop loss in pips
// Take profit distance in pips.
input double          InpTargetPips         = 30.0;               // Take profit in pips
// Percent of account balance risked per trade; drives the lot size.
input double          InpRiskPercent        = 1.0;                // Risk percent of balance
// Server-time hour at which the Friday exit fires; used only in Friday exit mode.
input int             InpFridayCloseHour    = 23;                 // Friday exit hour (server time)
// Magic number written on every order and used to recognise our own positions.
input long            InpMagic              = 20250101;           // Magic number
// Slippage allowed on market orders, in points.
input int             InpSlippage           = 20;                 // Slippage in points
// Close a still-open position before a new week starts instead of carrying it.
input bool            InpCloseBeforeNewWeek = true;               // Close any position before a new week
// Name of the CSV trade log written under MQL5/Files.
input string          InpCsvFileName        = "EA_MondayLong_log.csv"; // CSV log file name
// Also print every log line to the Experts tab.
input bool            InpPrintLog           = true;               // Print log to Experts tab
// Diagnostic mode: log every entry decision with the boundary time, tick time,
// their distance, the stops level, the pip size and the computed lot size.
input bool            InpVerbose            = false;              // Verbose entry diagnostics

//+------------------------------------------------------------------+
//| Globals                                                          |
//+------------------------------------------------------------------+
CTrade   g_trade;                            // standard library trade helper
double   g_pip            = 0.0;             // pip size in price terms, derived from digits
double   g_point          = 0.0;             // symbol point
int      g_digits         = 0;               // symbol digits
double   g_tickValue      = 0.0;             // tick value per lot in account currency
double   g_tickSize       = 0.0;             // price change of one tick
double   g_volumeStep     = 0.0;             // broker volume step
double   g_stopLevelPts   = 0.0;             // broker minimum stop distance in points
bool     g_tradingEnabled = false;           // false when a precondition failed
int      g_csv            = INVALID_HANDLE;  // open CSV log handle
string   g_pendingReason  = "";              // reason for a close this EA requested
string   g_gvName         = "";              // persisted "already entered this week" flag
bool     g_d1Warned       = false;           // one-shot log when D1 history is not ready
datetime g_lastWeekSeen   = 0;               // week start of the previous tick
datetime g_skipLogged     = 0;               // week whose Monday-close skip was logged

//+------------------------------------------------------------------+
//| Logging                                                          |
//+------------------------------------------------------------------+
void Log(const string text)
  {
   if(InpPrintLog)
      Print(text);
  }

void LogError(const string text)
  {
   Print("ERROR: " + text);   // errors are always printed
  }

void VLog(const string text)
  {
   if(InpVerbose)
      Print("MondayLongEA diag: " + text);
  }

//+------------------------------------------------------------------+
//| Pip size derived from the symbol's digits                        |
//| 5-digit and 3-digit feeds quote a fractional point, so a pip is  |
//| ten points there; 4-digit and 2-digit feeds quote the pip itself.|
//+------------------------------------------------------------------+
double PipSize()
  {
   double point  = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   int    digits = (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS);
   if(digits == 3 || digits == 5)
      return(point * 10.0);
   return(point);
  }

//+------------------------------------------------------------------+
//| CSV log                                                          |
//+------------------------------------------------------------------+
bool CsvOpen()
  {
   g_csv = FileOpen(InpCsvFileName, FILE_READ | FILE_WRITE | FILE_CSV | FILE_ANSI, ',');
   if(g_csv == INVALID_HANDLE)
     {
      LogError("cannot open CSV log " + InpCsvFileName + " error " + IntegerToString(GetLastError()));
      return(false);
     }
   FileSeek(g_csv, 0, SEEK_END);
   if(FileTell(g_csv) == 0)
     {
      FileWrite(g_csv, "ticket", "entry_time", "entry_price", "exit_time", "exit_price",
                "lots", "stop_pips", "target_pips", "exit_reason", "pips_result",
                "profit", "balance_after");
      FileFlush(g_csv);
     }
   return(true);
  }

//+------------------------------------------------------------------+
//| Week arithmetic                                                  |
//| The week index of a bar comes from that bar's own open time,     |
//| anchored to Monday, and the week start is the open time of the   |
//| OLDEST D1 bar still inside the week. The boundary therefore      |
//| comes from the server's session times, not from an assumed 00:00.|
//+------------------------------------------------------------------+
long WeekIndex(const datetime t)
  {
   MqlDateTime st;
   TimeToStruct(t, st);
   int dow = st.day_of_week;          // 0 = Sunday
   if(dow == 0)
      dow = 7;                        // Sunday closes its own week
   long monday = (long)t - (long)((dow - 1) * 86400);
   return(monday / 604800);
  }

// D1 bars as a series, index 0 = the bar still forming. CopyRates both loads
// and syncs the higher timeframe. Bars() and iTime() on PERIOD_D1 can answer
// nothing in the Strategy Tester before that series exists, and an empty answer
// here used to end the tick with no log line at all: a silent dead end.
bool GetD1(MqlRates &rates[], const int count)
  {
   ArraySetAsSeries(rates, true);
   int copied = CopyRates(_Symbol, PERIOD_D1, 0, count, rates);
   if(copied < 2)
      return(false);
   //--- make sure index 0 really is the newest bar, whatever the copy did
   if(rates[0].time < rates[copied - 1].time)
      ArraySetAsSeries(rates, true);
   return(true);
  }

datetime WeekStartFrom(const MqlRates &rates[], const int n, const datetime now)
  {
   long     target = WeekIndex(now);
   datetime start  = 0;
   for(int i = 0; i < n; i++)
     {
      if(WeekIndex(rates[i].time) != target)
         break;
      start = rates[i].time;
     }
   return(start);
  }

int WeekBarIndex(const MqlRates &rates[], const int n, const datetime weekStart)
  {
   for(int i = 0; i < n; i++)
      if(rates[i].time == weekStart)
         return(i);
   return(-1);
  }

//--- persisted guard so a restart mid-week cannot enter twice
datetime EnteredWeek()
  {
   if(g_gvName == "" || !GlobalVariableCheck(g_gvName))
      return(0);
   return((datetime)(long)GlobalVariableGet(g_gvName));
  }

void MarkEntered(const datetime weekStart)
  {
   GlobalVariableSet(g_gvName, (double)(long)weekStart);
  }

//+------------------------------------------------------------------+
//| Initialisation                                                   |
//+------------------------------------------------------------------+
int OnInit()
  {
   g_digits       = (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS);
   g_point        = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   g_pip          = PipSize();
   g_tickValue    = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   g_tickSize     = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   g_volumeStep   = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   g_stopLevelPts = (double)SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL);
   g_gvName       = "MondayLongEA_" + _Symbol + "_" + IntegerToString(InpMagic) + "_entered_week";

   g_trade.SetExpertMagicNumber((ulong)InpMagic);
   g_trade.SetDeviationInPoints((ulong)InpSlippage);
   g_trade.SetTypeFillingBySymbol(_Symbol);

   //--- the one-line header a comparison starts from
   Print(StringFormat("MondayLongEA | symbol=%s digits=%d pip=%.5f tickValue=%.5f tickSize=%.5f volumeStep=%.2f accountCcy=%s stopsLevelPts=%.0f",
                      _Symbol, g_digits, g_pip, g_tickValue, g_tickSize, g_volumeStep,
                      AccountInfoString(ACCOUNT_CURRENCY), g_stopLevelPts));

   g_tradingEnabled = true;

   // A zero tick value or tick size is re-checked on every entry attempt,
   // because in the Strategy Tester they can still be zero at init and fill in
   // once the first tick has priced the symbol. Init only reports.
   if(g_tickValue <= 0.0 || g_tickSize <= 0.0)
      LogError(StringFormat("tick value %.5f or tick size %.5f is zero at init; the entry attempt will re-check it",
                            g_tickValue, g_tickSize));

   if(g_pip <= 0.0 || g_point <= 0.0)
     {
      g_tradingEnabled = false;
      LogError("pip size or point size is zero; EA will not trade");
     }

   double stopPoints = (g_point > 0.0) ? (InpStopPips * g_pip) / g_point : 0.0;
   if(g_point > 0.0 && g_stopLevelPts > 0.0)
     {
      if(g_stopLevelPts >= stopPoints)
        {
         g_tradingEnabled = false;
         LogError(StringFormat("broker StopsLevel %.0f points is not smaller than the %.0f point stop distance (%.1f pips); EA will not trade an unprotected position",
                               g_stopLevelPts, stopPoints, InpStopPips));
        }
      else
         Log(StringFormat("broker StopsLevel %.0f points, stop distance %.0f points: ok", g_stopLevelPts, stopPoints));
     }
   else
      Log("broker StopsLevel is zero: no minimum stop distance is enforced");

   //--- what the diagnostics need to explain a refusal
   VLog(StringFormat("init: symbol=%s d1Bars=%d stopDistancePoints=%.0f enteredWeekFlag=%s account=%s",
                     _Symbol, Bars(_Symbol, PERIOD_D1), stopPoints,
                     TimeToString(EnteredWeek(), TIME_DATE), IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))));

   CsvOpen();
   return(INIT_SUCCEEDED);
  }

void OnDeinit(const int reason)
  {
   Log(StringFormat("MondayLongEA stopped, reason %d", reason));
   if(g_csv != INVALID_HANDLE)
     {
      FileFlush(g_csv);
      FileClose(g_csv);
      g_csv = INVALID_HANDLE;
     }
  }

//+------------------------------------------------------------------+
//| Position helpers                                                 |
//+------------------------------------------------------------------+
bool FindOurPosition(ulong &ticket)
  {
   ticket = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(t == 0)
         continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol)
         continue;
      if((long)PositionGetInteger(POSITION_MAGIC) != InpMagic)
         continue;
      ticket = t;
      return(true);
     }
   return(false);
  }

//+------------------------------------------------------------------+
//| Lot size from the stop distance, tick value and tick size        |
//+------------------------------------------------------------------+
int VolumeDigits(const double step)
  {
   for(int d = 0; d <= 8; d++)
     {
      double f = MathPow(10.0, (double)d);
      if(MathAbs(step * f - MathRound(step * f)) < 0.0000001)
         return(d);
     }
   return(2);
  }

double CalcLots(const double stopPips)
  {
   double minLot = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double maxLot = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);

   if(g_tickValue <= 0.0 || g_tickSize <= 0.0 || g_pip <= 0.0)
     {
      LogError("cannot size the trade: tick value, tick size or pip size is zero");
      return(0.0);
     }

   double lossPerLot = (stopPips * g_pip) / g_tickSize * g_tickValue;
   if(lossPerLot <= 0.0)
     {
      LogError("cannot size the trade: the stop distance values to zero money per lot");
      return(0.0);
     }

   double riskMoney = AccountInfoDouble(ACCOUNT_BALANCE) * InpRiskPercent / 100.0;
   double lots      = riskMoney / lossPerLot;

   if(g_volumeStep > 0.0)
      lots = MathFloor(lots / g_volumeStep) * g_volumeStep;
   if(lots < minLot)
     {
      Log(StringFormat("sized %.4f lots, below the broker minimum, using the minimum %.2f", lots, minLot));
      lots = minLot;
     }
   if(lots > maxLot)
      lots = maxLot;

   lots = NormalizeDouble(lots, VolumeDigits(g_volumeStep));
   return(lots);
  }

//+------------------------------------------------------------------+
//| Entry                                                            |
//+------------------------------------------------------------------+
void TryEnter(const datetime weekStart, const string trigger)
  {
   if(!g_tradingEnabled)
     {
      VLog(trigger + ": blocked, trading is disabled, see the init error above");
      return;
     }

   ulong existing = 0;
   if(FindOurPosition(existing))
     {
      VLog(trigger + ": blocked, a position is already open");
      return;
     }
   if((long)EnteredWeek() == (long)weekStart)
     {
      VLog(trigger + ": blocked, week " + TimeToString(weekStart, TIME_DATE) + " is already marked as entered");
      return;
     }

   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   if(ask <= 0.0)
     {
      LogError("ask price is zero, entry skipped");
      return;
     }

   double sl = NormalizeDouble(ask - InpStopPips * g_pip, g_digits);
   double tp = NormalizeDouble(ask + InpTargetPips * g_pip, g_digits);
   if(sl <= 0.0 || tp <= ask)
     {
      LogError(StringFormat("invalid levels for ask %.5f: SL %.5f TP %.5f, entry skipped", ask, sl, tp));
      return;
     }

   //--- the broker's stop distance, re-read at the moment of entry
   double stopsNow = (double)SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL);
   if(g_point > 0.0 && stopsNow > 0.0 && stopsNow >= (InpStopPips * g_pip) / g_point)
     {
      LogError(StringFormat("entry skipped: StopsLevel %.0f points is not smaller than the %.0f point stop, so the stop would be rejected",
                            stopsNow, (InpStopPips * g_pip) / g_point));
      return;
     }

   double lots = CalcLots(InpStopPips);
   if(lots <= 0.0)
      return;

   VLog(StringFormat("%s: entering | weekStart=%s now=%s distance=%ds stopsLevel=%.0f pip=%.5f lots=%.2f ask=%.5f sl=%.5f tp=%.5f",
                     trigger,
                     TimeToString(weekStart, TIME_DATE | TIME_MINUTES),
                     TimeToString(TimeCurrent(), TIME_DATE | TIME_MINUTES),
                     (int)(TimeCurrent() - weekStart),
                     stopsNow, g_pip, lots, ask, sl, tp));

   double margin = 0.0;
   if(!OrderCalcMargin(ORDER_TYPE_BUY, _Symbol, lots, ask, margin))
     {
      LogError(StringFormat("OrderCalcMargin failed, error %d, entry skipped", GetLastError()));
      return;
     }
   double freeMargin = AccountInfoDouble(ACCOUNT_MARGIN_FREE);
   if(margin > freeMargin)
     {
      Log(StringFormat("%s: entry skipped, margin %.2f needed and %.2f free", trigger, margin, freeMargin));
      return;
     }

   g_pendingReason = "";
   if(!g_trade.Buy(lots, _Symbol, ask, sl, tp, "MondayLongEA"))
     {
      LogError(StringFormat("%s: buy failed retcode %d (%s)", trigger,
                            (int)g_trade.ResultRetcode(), g_trade.ResultRetcodeDescription()));
      return;
     }

   MarkEntered(weekStart);                            // persisted, survives a restart

   ulong ticket = 0;
   if(!FindOurPosition(ticket))
     {
      LogError("order accepted but no position is visible yet; the week is marked as entered");
      return;
     }

   double posSl    = PositionGetDouble(POSITION_SL);
   double posTp    = PositionGetDouble(POSITION_TP);
   double posPrice = PositionGetDouble(POSITION_PRICE_OPEN);
   double posLots  = PositionGetDouble(POSITION_VOLUME);

   if(posSl <= 0.0 || posTp <= 0.0)
      LogError("position " + IntegerToString((long)ticket) +
               StringFormat(" opened without both levels (SL %.5f TP %.5f); a level was rejected and this trade is unprotected", posSl, posTp));

   Log(StringFormat("%s: bought %.2f lots at %.5f SL %.5f TP %.5f ticket %s",
                    trigger, posLots, posPrice, posSl, posTp, IntegerToString((long)ticket)));
  }

//+------------------------------------------------------------------+
//| Close a position this EA owns                                    |
//+------------------------------------------------------------------+
bool CloseOurPosition(const string reason)
  {
   ulong ticket = 0;
   if(!FindOurPosition(ticket))
      return(false);

   g_pendingReason = reason;
   if(!g_trade.PositionClose(ticket, (ulong)InpSlippage))
     {
      LogError("close of " + IntegerToString((long)ticket) + StringFormat(" failed retcode %d (%s)",
               (int)g_trade.ResultRetcode(), g_trade.ResultRetcodeDescription()));
      g_pendingReason = "";
      return(false);
     }
   Log("closing " + IntegerToString((long)ticket) + " reason " + reason);
   return(true);
  }

//+------------------------------------------------------------------+
//| True once the Friday session is over: either the configured hour |
//| has been reached in server time, or the broker's own Friday      |
//| session end is within a minute. Whichever comes first.           |
//+------------------------------------------------------------------+
bool FridaySessionEnded()
  {
   MqlDateTime st;
   TimeToStruct(TimeCurrent(), st);
   if(st.day_of_week != 5)
      return(false);
   if(st.hour >= InpFridayCloseHour)
      return(true);

   long secNow = (long)st.hour * 3600 + (long)st.min * 60 + (long)st.sec;
   datetime from = 0;
   datetime to   = 0;
   for(int i = 0; i < 8; i++)
     {
      if(!SymbolInfoSessionTrade(_Symbol, FRIDAY, (uint)i, from, to))
         break;
      if((long)to > 0 && secNow >= (long)to - 60)
         return(true);
     }
   return(false);
  }

//+------------------------------------------------------------------+
//| Time based exit, used when neither level was hit                 |
//+------------------------------------------------------------------+
void CheckTimeExit()
  {
   ulong ticket = 0;
   if(!FindOurPosition(ticket))
      return;

   datetime entryTime = (datetime)PositionGetInteger(POSITION_TIME);

   if(InpExitMode == EXIT_FRIDAY_CLOSE)
     {
      if(FridaySessionEnded())
         CloseOurPosition("TIME");
      return;
     }

   //--- fixed bars: count COMPLETED daily bars opened after the entry
   MqlRates d1[];
   if(!GetD1(400, d1))
      return;
   int barsHeld = 0;
   int total    = ArraySize(d1);
   for(int i = 1; i < total; i++)                    // index 0 is still forming
     {
      if(d1[i].time <= entryTime)
         break;
      barsHeld++;
     }
   if(barsHeld >= InpBarsToHold)
      CloseOurPosition("TIME");
  }

//+------------------------------------------------------------------+
//| One CSV row per closed trade                                     |
//+------------------------------------------------------------------+
void OnTradeTransaction(const MqlTradeTransaction &trans,
                        const MqlTradeRequest &request,
                        const MqlTradeResult &result)
  {
   if(trans.type != TRADE_TRANSACTION_DEAL_ADD)
      return;
   if(trans.symbol != _Symbol)
      return;
   if(!HistoryDealSelect(trans.deal))
      return;
   if((long)HistoryDealGetInteger(trans.deal, DEAL_MAGIC) != InpMagic)
      return;
   if((ENUM_DEAL_ENTRY)HistoryDealGetInteger(trans.deal, DEAL_ENTRY) != DEAL_ENTRY_OUT)
      return;

   ulong    positionId = (ulong)HistoryDealGetInteger(trans.deal, DEAL_POSITION_ID);
   datetime exitTime   = (datetime)HistoryDealGetInteger(trans.deal, DEAL_TIME);
   double   exitPrice  = HistoryDealGetDouble(trans.deal, DEAL_PRICE);
   double   lots       = HistoryDealGetDouble(trans.deal, DEAL_VOLUME);
   double   profit     = HistoryDealGetDouble(trans.deal, DEAL_PROFIT)
                       + HistoryDealGetDouble(trans.deal, DEAL_SWAP)
                       + HistoryDealGetDouble(trans.deal, DEAL_COMMISSION);
   ENUM_DEAL_REASON dealReason = (ENUM_DEAL_REASON)HistoryDealGetInteger(trans.deal, DEAL_REASON);

   //--- matching entry deal gives the entry price and time
   datetime entryTime  = 0;
   double   entryPrice = 0.0;
   if(HistorySelectByPosition(positionId))
     {
      int deals = HistoryDealsTotal();
      for(int i = 0; i < deals; i++)
        {
         ulong d = HistoryDealGetTicket(i);
         if(d == 0)
            continue;
         if((ENUM_DEAL_ENTRY)HistoryDealGetInteger(d, DEAL_ENTRY) != DEAL_ENTRY_IN)
            continue;
         entryTime  = (datetime)HistoryDealGetInteger(d, DEAL_TIME);
         entryPrice = HistoryDealGetDouble(d, DEAL_PRICE);
         break;
        }
     }

   string reason = "MANUAL";
   if(dealReason == DEAL_REASON_SL)
      reason = "SL";
   else if(dealReason == DEAL_REASON_TP)
      reason = "TP";
   else if(g_pendingReason != "")
      reason = g_pendingReason;
   g_pendingReason = "";

   double pips = 0.0;
   if(entryPrice > 0.0 && g_pip > 0.0)
      pips = (exitPrice - entryPrice) / g_pip;

   double balanceAfter = AccountInfoDouble(ACCOUNT_BALANCE);

   if(g_csv == INVALID_HANDLE)
      CsvOpen();
   if(g_csv != INVALID_HANDLE)
     {
      FileWrite(g_csv,
                IntegerToString((long)positionId),
                TimeToString(entryTime, TIME_DATE | TIME_MINUTES),
                DoubleToString(entryPrice, g_digits),
                TimeToString(exitTime, TIME_DATE | TIME_MINUTES),
                DoubleToString(exitPrice, g_digits),
                DoubleToString(lots, 2),
                DoubleToString(InpStopPips, 1),
                DoubleToString(InpTargetPips, 1),
                reason,
                DoubleToString(pips, 1),
                DoubleToString(profit, 2),
                DoubleToString(balanceAfter, 2));
      FileFlush(g_csv);
     }

   Log(StringFormat("closed %s reason %s pips %.1f profit %.2f balance %.2f",
                    IntegerToString((long)positionId), reason, pips, profit, balanceAfter));
  }

//+------------------------------------------------------------------+
//| Tick handler                                                     |
//+------------------------------------------------------------------+
void OnTick()
  {
   datetime now = TimeCurrent();

   //--- D1 series, loaded through CopyRates so the tester syncs it
   MqlRates d1[];
   if(!GetD1(400, d1))
     {
      if(!g_d1Warned)
        {
         g_d1Warned = true;
         Log("waiting for D1 history: no daily bars yet, the entry gate stays shut until they arrive");
        }
      VLog("no D1 bars from CopyRates on this tick");
      return;
     }
   g_d1Warned = false;

   int      n         = ArraySize(d1);
   datetime weekStart = WeekStartFrom(d1, n, now);
   if(weekStart == 0)
     {
      VLog("week start not resolved for tick " + TimeToString(now, TIME_DATE | TIME_MINUTES));
      return;
     }

   int weekBar = WeekBarIndex(d1, n, weekStart);
   if(weekBar < 0)
      return;

   if(weekStart != g_lastWeekSeen)
     {
      g_lastWeekSeen = weekStart;
      VLog(StringFormat("new week | weekStart=%s tick=%s weekBarIndex=%d d1Bars=%d enteredFlag=%s",
                        TimeToString(weekStart, TIME_DATE | TIME_MINUTES),
                        TimeToString(now, TIME_DATE | TIME_MINUTES),
                        weekBar, n,
                        TimeToString(EnteredWeek(), TIME_DATE)));
     }

   //--- safety switch: never carry a position across a week boundary
   if(InpCloseBeforeNewWeek)
     {
      ulong ticket = 0;
      if(FindOurPosition(ticket))
        {
         datetime posTime = (datetime)PositionGetInteger(POSITION_TIME);
         if(WeekIndex(posTime) != WeekIndex(weekStart))
            CloseOurPosition("MANUAL");
        }
     }

   if(InpEntryMode == ENTRY_FIRST_TICK)
     {
      //--- the week's first daily bar is still forming: this is the boundary
      if(weekBar == 0)
         TryEnter(weekStart, "first tick of week " + TimeToString(weekStart, TIME_DATE));
      else
         VLog(StringFormat("entry window closed for this week: weekBarIndex=%d, the first daily bar has already closed", weekBar));
     }
   else
     {
      //--- the week's first daily bar has closed: that is the Monday bar close
      if(weekBar == 1)
        {
         MqlDateTime st;
         TimeToStruct(weekStart, st);
         if(st.day_of_week == 1)
            TryEnter(weekStart, "Monday bar close " + TimeToString(weekStart, TIME_DATE));
         else if(g_skipLogged != weekStart)
           {
            g_skipLogged = weekStart;
            Log("week starting " + TimeToString(weekStart, TIME_DATE) +
                " has no Monday daily bar on this feed, so the Monday-close entry is skipped for that week");
           }
        }
     }

   CheckTimeExit();
  }
