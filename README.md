# HTTPBin performance test assessment

JMeter XML plans and historical sample results for a performance testing assessment.

## Safe execution

The checked-in legacy plans include non-local endpoints and high thread counts. **Do not execute them against external services without authorization.** CI performs offline XML validation only; it does not send requests or certify performance.

Start an isolated HTTPBin service with `docker compose up -d` (loopback port 8080). Before running JMeter, create and review a loopback-only plan, check redirects, remove external samplers, use synthetic inputs and agree workload limits. Configure explicit error-rate and latency thresholds. See SECURITY.md.

Historical results are not evidence of a current passing build. Keep new reports and credentials out of Git.

## Offline performance quality gate

Evaluate a fresh CSV/JTL without running a load test:

    python scripts/quality_gate.py results/new-run.jtl --max-p95-ms 500 --max-error-pct 1 --min-samples 100

The thresholds are illustrative; agree on workload-specific SLOs. Exit code 0 means pass, 1 means a threshold failed, and 2 means invalid input. Empty results cannot pass. Run regression tests with `python -m unittest scripts.test_quality_gate`.
