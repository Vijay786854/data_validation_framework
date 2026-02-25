ETL Database Validation Automation Framework
Project Overview

This is a beginner-level automation project built using Python and Pytest to perform database validation for ETL testing.

The framework connects to an Oracle database, executes SQL queries, and compares data between source and target tables.

Features

Connects to Oracle DB using cx_Oracle

Executes SQL queries

Validates:

Row count comparison

Null value checks

Duplicate record detection

Source vs Target data comparison

Generates HTML test report using pytest-html

Tech Stack

Python

Pytest

cx_Oracle

Pandas

Oracle Database

Project Structure
db_automation_framework/
│
├── tests/
├── utils/
├── requirements.txt
├── pytest.ini
└── README.md
How to Run the Project

Install dependencies:

pip install -r requirements.txt

Run tests:

pytest --html=report.html
Purpose

This project was created to practice backend automation and strengthen skills in:

Python scripting

Database automation

ETL validation testing

Pytest framework