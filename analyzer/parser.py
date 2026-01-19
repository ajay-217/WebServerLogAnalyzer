import re

log_pattern = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?"\w+\s(?P<endpoint>\/\S*)\sHTTP.*?"\s(?P<status>\d{3})'
)

def parse_log_line(line):
    match = log_pattern.search(line)
    if not match:
        return None

    return {
        "ip": match.group("ip"),
        "endpoint": match.group("endpoint"),
        "status": int(match.group("status"))
    }
