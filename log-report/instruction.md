There is an Apache access log located at `/app/access.log`.

Analyze the log and generate a JSON report.

Save the report to `/app/report.json`.

The output file must contain valid JSON only.

The JSON value must be an object containing exactly these keys:

- "total_requests": Integer. Total number of non-empty log entries.
- "unique_ips": Integer. Number of distinct client IP addresses.
- "top_path": String. Request path that occurs most frequently.
- "top_ip": String. Client IP address that made the most requests.
- "method_counts": Object. Keys are HTTP methods and values are request counts.
- "status_counts": Object. Keys are HTTP status codes as strings and values are response counts.
- "bytes_sent": Integer. Sum of the response-size field across all log entries.
- "top_status": String. HTTP status code that appears most frequently.

If multiple values tie for most frequent, choose the lexicographically smallest value.
