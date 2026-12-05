# Polling and Survey Tool

## 1. Project Overview

The Polling and Survey Tool is a web-based application that allows users to create polls, participate in voting, and view poll results.

The system provides a simple platform for collecting opinions and presenting voting results.

## 2. Project Objectives

- To allow users to register and log in securely.
- To enable authenticated users to create polls.
- To allow users to vote on available poll options.
- To prevent users from voting more than once in the same poll.
- To display voting results, including the total votes and percentages.

## 3. Technologies Used

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Django |
| API | Django REST Framework |
| Database | PostgreSQL (Supabase) |
| Development Environment | Visual Studio Code |

## 4. Main Features

- User registration
- User authentication and login
- User dashboard
- Poll creation
- Multiple voting options
- Vote submission
- Duplicate-vote prevention
- Poll results and percentage calculation
- Logout and access restrictions

## 5. User Roles

**Poll Creator:** Creates polls and can participate in voting.

**Voter:** Registers, logs in, views available polls, and submits votes.

## 6. Database

The application uses a PostgreSQL database hosted on Supabase.

The main database models are:
- Poll
- Option
- Vote

## 7. Security and Validation

The application includes:
- Token-based authentication.
- Protected voting and poll creation API endpoints.
- Duplicate-vote prevention.
- Poll option validation.
- Restrictions on accessing protected pages when logged out.

## 8. How to Run the Project

1. Open the project folder in Visual Studio Code.
2. Activate the Python virtual environment.
3. Configure the database credentials in the `.env` file.
4. Apply database migrations:

   `python manage.py migrate`

5. Start the Django development server:

   `python manage.py runserver`

6. Open the login page in your browser:

   `http://127.0.0.1:8000/api/login-page/`

## 9. Conclusion

The Polling and Survey Tool provides a platform for creating polls, collecting votes, and displaying results. It combines web technologies with a Django backend and a PostgreSQL database to support the main polling activities.