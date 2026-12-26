# Logging

Use the logging library the project has. For a new service: structured records with the
OpenTelemetry SDK, so that each one carries its trace and span ids.

- No `print` or `console.log` in production code. One logger per module.
- Log at boundaries (load, parse, persist, error), not inside tight loops.
- The message is one English sentence, without secrets, personal data or argument values.
- Fields: UTC timestamp, level, file, function, message and duration in milliseconds. Leave the
  duration empty when it was not measured.
- Build the console line in one formatter, from the same fields that are exported. Default layout:
  `{time} | {date} | {file} | {function} | {level} | {message} | {duration}`.
- Measure durations with one shared helper and a monotonic clock.
