# Money and dates

- Never calculate money with binary floats. Use a decimal type or integer minor units, and carry
  amounts through APIs as decimal strings or minor units.
- An amount always travels with its currency. Never add different currencies.
- Round once, at the edge, with an explicit mode (default: half-even).
- Unknown is not zero. Do not collapse them with a truthiness check or a default.
- Calculate totals in one place, normally the backend; the client only formats them.
- Store instants in UTC with their time zone. A calendar date (booking date, birthday) is a date,
  not an instant: do not derive it from a UTC timestamp or parse it as one.
- A daily job uses one fixed, documented cut-off hour.
