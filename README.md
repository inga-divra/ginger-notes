Ginger Notes is a simple web app built with Python, Django and SQLite.
In this app users can:
Register
Log in
Create private notes
Search for notes
Save recovery code in a secret vault

The app was created for Introduction to Cyber Security course 2026 at the University of Helsinki. The app is only for learning and testing. It demonstrates five security flaws from OWASP 2021: 

(1) Broken Access Control

(2) Cryptographic Failures 

(3) Injection

(4) Identification and Authentication Failures

(5) Security Logging and Monitoring Failures.

The flaws are active in code, and their fixes are included as comments.

Installation instructions:

Install python packages: python -m pip install -r requirements.txt

Create DB: python manage.py migrate

Start the server: python manage.py runserver

Open http://127.0.0.1:8000/  in browser and register a test account.


