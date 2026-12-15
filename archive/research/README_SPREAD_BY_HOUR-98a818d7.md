# Spread by hour: what to run and what to send back

Attach `SpreadByHour.mq5` in the Strategy Tester exactly as you run the book: EURUSD, M1, 2016.01.01 to
2025.12.30, and set the model to **Every tick based on real ticks**, because the whole point is the
spread that was actually in the history you backtested, not the broker's default. There are no inputs,
it places no orders, and it refuses to start outside the tester. It writes nothing to disk. Press Start
and wait; it prints one line per year while it runs and then a table in the Journal tab at the end.
Send me that Journal text, or the screenshot of it. The table gives the tick count, mean, median and p90
spread in pips for every hour of the server day and again for every hour of the London day, with the
London midnight hour called out on its own line, which is the number the entry-hour question turns on.
The last three lines are the clock: the server offset the program measured against the tester's own GMT
clock, what the European rule it assumed implies, and how often the two disagreed. Send those too, even
if they look boring, because they decide whether the London hours in the table can be read at face
value.
