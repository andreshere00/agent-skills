# Money and dates

Leads to verify, in any language:

- Binary floats anywhere in a money path: `Decimal(1.1)`, `Number()`, `parseFloat`, a schema that
  accepts floats.
- Rounding early or more than once; adding amounts of different currencies; amount without currency.
- A truthiness check or a default (`if amount:`, `or 0`, `?? 0`) turning zero and unknown into the
  same thing.
- Totals calculated in the client when the backend owns them.
- Calendar date derived from a UTC instant; date without time parsed as UTC, which can show the
  previous day; datetime without time zone.
- Deduplication by a provider reference that is not stable.
- Fee or movement classified without looking at the sign of the amount.
