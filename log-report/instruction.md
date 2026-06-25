You are given an Apache-style access log at `/app/access.log`. Analyze the
traffic in this log and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these fields:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses that
  appear in the log.
- `top_path` (string): the request path (e.g. `/index.html`) that appears
  most often across all requests in the log.

## Success criteria

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` matches the number of request lines in `/app/access.log`.
3. `unique_ips` matches the number of distinct client IP addresses in the log.
4. `top_path` matches the most frequently requested path in the log.