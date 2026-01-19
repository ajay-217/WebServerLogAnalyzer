📊 Web Server Log Analyzer – Hackathon Project
🚀 Overview

The Web Server Log Analyzer is a Python + Flask–based web application that analyzes web server log files to provide real-time insights, error detection, and security monitoring.
It visualizes traffic patterns, identifies suspicious activity, and helps developers and security teams debug server issues efficiently.

🎯 Key Objectives

Analyze large web server log files efficiently

Detect errors (4xx / 5xx) and suspicious behavior

Provide interactive dashboards with auto-refresh

Demonstrate file handling, exception handling, debugging, and context managers

Suitable for hackathons, cybersecurity demos, and DevOps monitoring

🗂 Project Directory Structure
WebServerLogAnalyzer/
│
├── data/
│   ├── server.log
│   └── test_logs/
│       ├── normal_traffic.log
│       ├── attack_traffic.log
│       ├── server_error.log
│       └── suspicious_activity.log
│
├── analyzer/
│   ├── __init__.py
│   ├── file_handler.py
│   ├── parser.py
│   ├── analyzer.py
│   └── context_manager.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── simulate_logs.py
├── app.py
├── requirements.txt
└── README.md

🧠 Concepts Covered (Hackathon Focus)
📁 File Handling

Reads large .log files efficiently

Supports multiple test log files

Uses buffered file reading for performance

🧩 Context Managers

Ensures safe file access using with open(...)

Prevents memory leaks and file lock issues

⚠️ Exception Handling

Handles:

Missing files

Corrupted log entries

Invalid formats

Prevents application crashes

🐞 Debugging

Logs parsing errors to logs/debug.log

Console logging for frontend debugging

Structured error tracking for analysis

🔍 Features
📊 Interactive Dashboard

HTTP status code distribution

Top client IP addresses

Most accessed endpoints

Auto-refresh every 5 seconds

🚨 Security Monitoring

Detects:

Brute-force login attempts

Unauthorized admin access

Directory scanning

Path traversal attacks

Highlights suspicious IP addresses

❌ Error Analysis

Displays detailed error request table

Separates 4xx and 5xx server errors

Helps in debugging broken endpoints

📥 Report Downloads

Export analyzed data as JSON

Export error reports as CSV

🔴 Real-Time Simulation

Simulated live traffic using simulate_logs.py

Demonstrates real-time monitoring

🧪 Sample Suspicious Activities Detected

Multiple 401 login failures

Repeated 403 admin access

Continuous 404 file scanning

Path traversal attempts (../../etc/passwd)

Server crashes (500, 502)

⚙️ Installation & Setup
1️⃣ Clone the Project
git clone <repository-url>
cd WebServerLogAnalyzer

2️⃣ Create Virtual Environment (Optional)
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Application
python app.py

5️⃣ Open in Browser
http://127.0.0.1:5000

🔴 Real-Time Demo (Optional)

Run this in another terminal to simulate live traffic:

python simulate_logs.py


The dashboard will auto-refresh and update charts in real time.

🧑‍⚖️ Hackathon Explanation (Short Pitch)

“Our system analyzes web server logs in real time using Python and Flask.
It uses robust file handling, exception handling, and context managers to safely process logs.
The dashboard visualizes traffic patterns, detects suspicious activity, and provides downloadable reports for security analysis.”

🛠 Technologies Used

Python

Flask

HTML, CSS, JavaScript

Chart.js

Jinja2 Templates

🌟 Future Enhancements

WebSocket-based real-time streaming

Machine learning–based anomaly detection

IP blocking and alert system

PDF security reports

Docker deployment

🏆 Conclusion

This project demonstrates how log analysis, debugging, and security monitoring can be combined into a single, user-friendly dashboard — making it ideal for hackathons, cybersecurity demos, and DevOps monitoring tools.
