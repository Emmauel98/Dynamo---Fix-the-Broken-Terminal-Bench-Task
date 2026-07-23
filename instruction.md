There is an access log located at /app/access.log. Parse this log file and produce a JSON report at /app/report.json.

The report must be valid JSON and contain exactly the following fields:

1. total_requests (integer): the total number of non-empty lines in the log file.
2. unique_ips (integer): the number of unique client IP addresses found in the log. The IP address is the first token on each line.
3. top_path (string): the most frequently requested request path. Extract the path from HTTP request lines (e.g. "GET /index.html HTTP/1.1"). If multiple paths are tied, return any one of them.

Additional requirements:
- Ignore empty lines.
- You may assume the log contains at least one valid request.
- The output must be written exactly to /app/report.json.x