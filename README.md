SQL Injection Vulnerability Scanner
Overview

The SQL Injection Vulnerability Scanner is a Python-based security assessment tool developed as part of the SyntecxHub Cyber Security Internship. The scanner automates the process of detecting common SQL Injection indicators by sending predefined payloads to an authorized local web application and analyzing the server's responses.

This project was developed strictly for educational and ethical purposes and was tested only within a controlled local environment.

 Features
Automated SQL Injection payload testing
HTTP request automation using Requests
SQL error detection
Response analysis
Concurrent scanning using ThreadPoolExecutor
Configurable rate limiting
Activity logging
Automatic report generation
Modular and beginner-friendly code
Ethical testing on authorized targets only
🛠 Technologies Used
Python 3.x
Flask
SQLite
Requests
ThreadPoolExecutor
Logging Module
Git & GitHub


Navigate to Project
cd Python-SQL-Injection-Scanner
Install Dependencies
pip install -r requirements.txt
 Running the Project
Step 1

Start the vulnerable Flask application.

python app.py
Step 2

Open another terminal and run

python scanner.py
Step 3

Provide the following input

Target URL:
http://127.0.0.1:5000/login

Parameter:
username
Sample Output
===========================================
SyntecxHub SQL Injection Scanner
===========================================

Payload: '
Status : 200

[Possible SQL Injection Detected]

Report Saved -> report.txt
Logs Saved -> scan.log
Generated Files

After every scan, the following files are automatically generated.

File	Description
report.txt	Scan summary
scan.log	Detailed activity log

 Learning Outcomes

Through this project, the following cybersecurity concepts were implemented:

SQL Injection fundamentals
Web vulnerability assessment
HTTP request automation
Response analysis
Logging mechanisms
Concurrent programming
Rate limiting
Ethical security testing
Disclaimer


 Author

Khadija
Cyber Security Intern
SYNTECXHUB