# Fabric Automation Activity

## Description
This project uses Python's Fabric library to automate MySQL server tasks locally via SSH. It installs MySQL, creates a database, and loads a SQL dump file - all from a single Python script.

## Requirements
- Python 3
- Fabric

## Installation
Install Fabric system-wide:
```bash
pip install fabric --break-system-packages
```

## File Structure
```
Fabric_automation_activity/
├── fabfile.py          # Main automation script
├── password.txt        # SSH password (do not share)
├── mysql_password.txt  # MySQL root password (do not share)
├── school_db_dump.sql      # SQL dump file
|__ requirements.txt    # requirements
|__ .gitignore          # add password.txt and mysql_password.txt
└── README.md
```

## Setup
Create the password files before running:
```bash
echo "your_ssh_password" > password.txt
echo "your_mysql_password" > mysql_password.txt
```

## Usage
Run the script:
```bash
python3 fabfile.py
```

This will automatically:
1. Check if MySQL is already installed (skips if it is)
2. Create a database called `sms_records_db`
3. Load the SQL dump into the database

## Database
The SQL dump (`school_db.sql`) contains a school management database with the following tables:

- **departments** - Science, Arts, Technology, Commerce
- **teachers** - Teacher details linked to departments
- **subjects** - Subjects linked to departments
- **teacher_subjects** - Which teachers teach which subjects
- **students** - Student details and enrollment dates
- **classes** - Subjects being taught in a specific semester
- **enrollments** - Students enrolled in classes with grades

## Creating a New SQL Dump
To export the database at any time:
```bash
mysqldump -u root -p sms_records_db > school_db_dump.sql
```

## Notes
- Never name your script `fabric.py` as it conflicts with the Fabric library
- Password files should never be committed to version control - add them to `.gitignore`
- The MySQL password warning `Using a password on the command line interface can be insecure` is expected and does not affect functionality
