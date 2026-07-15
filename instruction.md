\# Task: Parse access log and generate JSON report



An Apache-style access log is available at:



`/app/access.log`



Analyze the log file and create a JSON summary report at:



`/app/report.json`



The report must contain the following fields:



\- `total\_requests`: The total number of non-empty log entries.

\- `unique\_ips`: The number of unique client IP addresses found in the log.

\- `top\_path`: The URL path requested most frequently.



The generated JSON should have this structure:



```json

{

&#x20; "total\_requests": 6,

&#x20; "unique\_ips": 3,

&#x20; "top\_path": "/index.html"

}

```



\## Success Criteria



1\. Create `/app/report.json`.

2\. The file must contain valid JSON with the fields:

&#x20;  - `total\_requests`

&#x20;  - `unique\_ips`

&#x20;  - `top\_path`

3\. The values must match the contents of `/app/access.log`.

