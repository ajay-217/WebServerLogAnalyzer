from collections import Counter, defaultdict
from analyzer.parser import parse_log_line

def analyze_logs(filepath):
    status_codes = Counter()
    ip_counter = Counter()
    endpoint_counter = Counter()
    suspicious_ips = Counter()
    error_details = []

    total_lines = 0
    error_lines = 0

    with open(filepath, "r") as file:
        for line in file:
            parsed = parse_log_line(line)
            if not parsed:
                continue

            total_lines += 1

            ip = parsed["ip"]
            status = parsed["status"]
            endpoint = parsed["endpoint"]

            status_codes[status] += 1
            ip_counter[ip] += 1
            endpoint_counter[endpoint] += 1

            # Error detection
            if status >= 400:
                error_lines += 1
                error_details.append({
                    "ip": ip,
                    "endpoint": endpoint,
                    "status": status
                })

            # Suspicious IP detection
            if ip_counter[ip] > 3:
                suspicious_ips[ip] = ip_counter[ip]

    success_rate = round(
        ((total_lines - error_lines) / total_lines) * 100, 2
    ) if total_lines else 0

    return {
        "status_codes": dict(status_codes),
        "top_ips": dict(ip_counter.most_common(5)),
        "top_endpoints": dict(endpoint_counter.most_common(5)),
        "suspicious_ips": dict(suspicious_ips),
        "error_details": error_details,
        "summary": {
            "total_lines": total_lines,
            "error_lines": error_lines,
            "success_rate": success_rate
        }
    }
