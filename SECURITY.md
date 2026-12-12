# Safe performance testing

The legacy plans contain external sampler destinations and high thread counts. They must not be run against public or third-party services without explicit permission. The PR replaces automatic execution with an offline XML check; this is not a performance quality gate. Build a separately reviewed loopback-only plan and define error-rate and latency thresholds before restoring automatic load tests.

Use synthetic test data only. The replacement users.csv is deliberately nonfunctional sample data. Existing history, copied reports and other data files must be reviewed for credentials and personal data; rotate any real passwords. Do not commit raw results or logs. The Compose file starts HTTPBin only, not JMeter.
