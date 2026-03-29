# IQCentre Registration System

A simple system to register students and lecturers.

## Features
- Register Students with Name, Email, and Course.
- Register Lecturers with Name, Email, and Department.
- List all registered students and lecturers.

## Setup
1. Initialize the database:
   ```bash
   python3 -m src.iqcentre.cli init-db
   ```

## Usage
### Register a Student
```bash
python3 -m src.iqcentre.cli register-student <First_Name> <Last_Name> <Email> <Course>
```

### List Students
```bash
python3 -m src.iqcentre.cli list-students
```

### Register a Lecturer
```bash
python3 -m src.iqcentre.cli register-lecturer <First_Name> <Last_Name> <Email> <Department>
```

### List Lecturers
```bash
python3 -m src.iqcentre.cli list-lecturers
```

## Running Tests
```bash
python3 -m unittest discover tests
```
