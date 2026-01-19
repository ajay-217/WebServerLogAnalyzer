import json
import argparse
from analyzer.analyzer import analyze_logs
from analyzer.context_manager import LogSession

def main():
    parser = argparse.ArgumentParser(description="Web Server Log Analyzer")
    parser.add_argument(
        "--file",
        type=str,
        required=True,
        help="Path to the server log file"
    )
    args = parser.parse_args()

    with LogSession(args.file):
        result = analyze_logs(args.file)

    print("\n📊 Log Analysis Summary")
    print(json.dumps(result, indent=4))

    with open("logs/report.json", "w") as file:
        json.dump(result, file, indent=4)

    print("\n📁 Report saved as logs/report.json")

if __name__ == "__main__":
    main()
