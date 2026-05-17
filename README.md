Here is a clean and professional `README.md`. Create it in your main project folder:

```text
Examination Module/README.md
```

Then paste this content:

````markdown
# Examination Module

A full-stack Examination Module built as part of the Robokalam assignment.  
This project allows students to log in, view available exams, attempt MCQ-based questions, submit answers, and view automatically calculated results.

The backend is built using Django REST Framework with JWT authentication, and the frontend is built using HTML, CSS, and JavaScript.

---

## Features

- Student login using JWT authentication
- View available exams
- Attempt MCQ-based exams
- Submit selected answers
- Automatic score calculation
- Result display with percentage
- CRUD APIs for exams and questions
- Database integration using SQLite
- Django admin panel for managing exams and questions
- API testing using Postman
- Clean and responsive frontend UI

---

## Tech Stack

### Backend

- Python
- Django
- Django REST Framework
- Simple JWT Authentication
- SQLite Database
- Django CORS Headers

### Frontend

- HTML
- CSS
- JavaScript

### Tools

- VS Code
- Postman
- GitHub

---

## Project Structure

```bash
Examination Module/
│
├── backend/
│   ├── exam_project/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── exams/
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── migrations/
│   │
│   ├── manage.py
│   └── venv/
│
├── frontend/
│   ├── login.html
│   ├── exams.html
│   ├── exam.html
│   ├── result.html
│   ├── style.css
│   ├── login.js
│   ├── exams.js
│   ├── exam.js
│   └── result.js
│
├── screenshots/
│
├── README.md
└── .gitignore
````

---

## Backend Setup Instructions

### 1. Navigate to the backend folder

```bash
cd backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

For Windows CMD:

```bash
venv\Scripts\activate
```

### 4. Install required packages

```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
```

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser

```bash
python manage.py createsuperuser
```

### 7. Run the backend server

```bash
python manage.py runserver
```

The backend server will run at:

```text
http://127.0.0.1:8000/
```

---

## Frontend Setup Instructions

Open the project in VS Code.

Go to the `frontend` folder and open:

```text
login.html
```

Run it using the VS Code Live Server extension.

The frontend connects to the backend API using:

```text
http://127.0.0.1:8000/api
```

Make sure the Django backend server is running before using the frontend.

---

## Admin Panel

The Django admin panel is available at:

```text
http://127.0.0.1:8000/admin/
```

Admin can manage:

* Exams
* Questions
* Submissions

---

## API Endpoints

### Authentication APIs

| Method | Endpoint              | Description                    |
| ------ | --------------------- | ------------------------------ |
| POST   | `/api/register/`      | Register a new student         |
| POST   | `/api/login/`         | Login and get JWT access token |
| POST   | `/api/token/refresh/` | Refresh JWT access token       |

---

### Exam APIs

| Method | Endpoint                | Description         |
| ------ | ----------------------- | ------------------- |
| GET    | `/api/exams/`           | Get all exams       |
| POST   | `/api/exams/`           | Create a new exam   |
| GET    | `/api/exams/<exam_id>/` | Get exam details    |
| PUT    | `/api/exams/<exam_id>/` | Update exam details |
| DELETE | `/api/exams/<exam_id>/` | Delete exam         |

---

### Question APIs

| Method | Endpoint                          | Description                   |
| ------ | --------------------------------- | ----------------------------- |
| GET    | `/api/exams/<exam_id>/questions/` | Get all questions for an exam |
| POST   | `/api/exams/<exam_id>/questions/` | Add a question to an exam     |
| GET    | `/api/questions/<question_id>/`   | Get question details          |
| PUT    | `/api/questions/<question_id>/`   | Update question               |
| DELETE | `/api/questions/<question_id>/`   | Delete question               |

---

### Submission and Result APIs

| Method | Endpoint                       | Description                             |
| ------ | ------------------------------ | --------------------------------------- |
| POST   | `/api/exams/<exam_id>/submit/` | Submit exam answers and calculate score |
| GET    | `/api/results/`                | View submitted results                  |

---

## Authentication Flow

1. Student logs in using username and password.
2. Backend returns JWT access and refresh tokens.
3. The frontend stores the access token in local storage.
4. Protected APIs are called using the access token.
5. The access token is passed in the request header as:

```text
Authorization: Bearer <access_token>
```

---

## Database Models

### Exam Model

Stores exam information.

Fields:

* title
* description
* duration_minutes
* created_at

### Question Model

Stores MCQ questions.

Fields:

* exam
* question_text
* option_a
* option_b
* option_c
* option_d
* correct_answer

### Submission Model

Stores student result information.

Fields:

* user
* exam
* score
* total_questions
* submitted_at

---

## Sample Login Credentials

```text
Username: student1
Password: student123
```

---

## Sample Submit Exam Request

```json
{
  "answers": [
    {
      "question_id": 1,
      "selected_answer": "B"
    },
    {
      "question_id": 2,
      "selected_answer": "C"
    },
    {
      "question_id": 3,
      "selected_answer": "C"
    }
  ]
}
```

---

## Sample Submit Exam Response

```json
{
  "message": "Exam submitted successfully",
  "submission_id": 1,
  "score": 3,
  "total_questions": 3,
  "percentage": 100.0
}
```

---

## Security Implementation

* JWT token-based authentication is implemented.
* Protected APIs require a valid access token.
* Students cannot access exams, questions, submissions, or results without login.
* Correct answers are not exposed in the frontend question API.
* Score calculation is handled on the backend to avoid frontend manipulation.

---

## Frontend Pages

### Login Page

Allows students to log in using username and password.

### Available Exams Page

Displays all available exams fetched from the backend API.

### Attempt Exam Page

Displays MCQ questions and allows students to select answers.

### Result Page

Displays the score and percentage after submission.

---

## Screenshots

Screenshots are included in the `screenshots` folder.

Suggested screenshots:

* Login page
* Available exams page
* Attempt exam page
* Result page
* Postman login API
* Postman exams API
* Postman submit API
* Django admin panel

---

## How to Test the Project

1. Start the Django backend server.

```bash
python manage.py runserver
```

2. Open the frontend using Live Server.

```text
frontend/login.html
```

3. Log in using the student credentials.

```text
Username: student1
Password: student123
```

4. Select an exam.
5. Attempt the questions.
6. Submit the exam.
7. View the result.

---

## Video Explanation

The video explanation covers:

* Project folder structure
* Backend models
* API logic
* JWT authentication
* Database design
* Postman API testing
* Frontend and backend connection
* Final working demo

---

## Author

**CHOLLANGI MEGHANA HARINI**

```
```
