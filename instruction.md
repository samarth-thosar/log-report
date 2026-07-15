There is an Apache-style access log at /app/access.log in the working directory.
Parse it and write a JSON summary report to /app/report.json.

The report must satisfy all of the following:

1. /app/report.json exists and contains a single JSON object.
2. It has a field "total_requests" (integer): the total number of log lines
   (requests) in /app/access.log.
3. It has a field "unique_ips" (integer): the number of distinct client IP
   addresses that appear in the log.
4. It has a field "top_path" (string): the request path (e.g. "/index.html")
   that appears most often in the log.
