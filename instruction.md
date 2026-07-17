# Log Report Analysis Task

## Objective
Analyze an Apache-style access log and generate a JSON report summarizing key statistics: total request count, unique client IPs, and the most frequently accessed path.

## Task Description
Parse the access log file (`environment/access.log`) and produce a structured JSON report that contains:
- **total_requests**: Total number of HTTP requests
- **unique_ips**: Count of distinct client IP addresses
- **top_path**: Most frequently accessed resource path

Save the report to `/app/report.json` (or local equivalent via environment variables).

## Solution Implementation

### Python Script: `solution/solve.py`
The main analysis script uses:
- `collections.Counter` for efficient counting of paths and IP tracking
- `re` module to extract paths from Apache Combined Log Format lines
- `json` module to serialize results

**Key Implementation Details:**
- Reads from environment variable `LOG_PATH` (defaults to `/environment/access.log`)
- Writes to environment variable `REPORT_PATH` (defaults to `/app/report.json`)
- Skips empty lines in the log file
- Uses regex to match HTTP method and path: `r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) '`

### Environment Variables
For local testing:
```bash
$env:LOG_PATH = "environment/access.log"
$env:REPORT_PATH = "environment/report.json"
python solution/solve.py
```

## Testing & Verification

### Test Suite: `tests/test_outputs.py`
Comprehensive Pydantic-based validation with 4 tests:

1. **test_report_exists()** - Verifies output file was created
2. **test_report_nonempty()** - Ensures file contains data
3. **test_report_valid_schema()** - Validates JSON structure and field constraints using Pydantic
4. **test_report_correct_values()** - Confirms statistics match expected values (6 requests, 3 IPs, /index.html)

### LogReport Model
Uses Pydantic for schema validation with constraints:
- `total_requests`: Must be positive integer
- `unique_ips`: Must be positive integer, ≤ total_requests
- `top_path`: Must be valid HTTP path starting with "/"

## Docker Setup

### Dockerfile: `environment/Dockerfile`
Builds a containerized environment with:
- Python base image
- pytest and pytest-json-ctrf for testing
- Pydantic for data validation
- Copies access log to `/environment/access.log`
- Copies solution script to `/app/solve.py`
- Copies tests to `/app/tests`

**Build from project root:**
```bash
docker build -f environment/Dockerfile -t log-report:latest .
```

**Run:**
```bash
docker run log-report:latest
```

## Configuration Files

### task.toml
- Specifies artifacts as array: `artifacts = ["/app/report.json"]`
- Includes dockerfile path: `dockerfile = "environment/Dockerfile"`
- Includes instruction path: `instruction = "instruction.md"`
- Defines metadata, timeouts, and environment specs

## Expected Output

### Report Format
```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```

### Access Log Sample
```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
192.168.0.2 - - [16/Jun/2026:10:00:02 +0000] "GET /about.html HTTP/1.1" 200 512
...
```

## Troubleshooting

### Common Issues
1. **FileNotFoundError on paths** - Ensure environment variables are set correctly, or run within Docker container
2. **Docker build failures** - Build from project root with `-f environment/Dockerfile` flag
3. **Test failures** - Verify pydantic is installed: `pip install pydantic`
4. **Harbor issues** - Ensure task.toml has `artifacts` as a list (array), not string

### Dependencies
- Python 3.8+
- pytest 8.4.1
- pytest-json-ctrf 0.3.5
- pydantic (latest)

## Success Criteria
✅ Report file exists at `/app/report.json`  
✅ Report contains valid JSON matching LogReport schema  
✅ Statistics are accurate (6 requests, 3 IPs, /index.html as top path)  
✅ All tests pass without errors
