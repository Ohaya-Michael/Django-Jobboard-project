# Django Job Board

A job board web application built with Django and Bootstrap 5, where users can browse jobs, save favourites, and submit full applications.

---

## Features

- Browse and filter job listings by type and location
- Save / unsave jobs (authenticated users)
- Apply for jobs with a full application form (name, email, phone, CV upload, cover letter)
- One application per user per job enforced at model and view level
- Application status tracking: `pending → reviewed → accepted / rejected`
- Admin panel to manage jobs and update application statuses inline
- User registration, login, and logout with a custom user model

---

## Tech Stack

- Python 3.12+
- Django 5.x
- SQLite (development)
- Bootstrap 5

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/job-board.git
cd job-board
```

### 2. Create and activate a virtual environment
```bash
python -m venv django_venv

# Windows
django_venv\Scripts\activate

# macOS / Linux
source django_venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply migrations
```bash
cd web
python manage.py migrate
```

### 5. Create a superuser
```bash
python manage.py createsuperuser
```

### 6. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000`

---

## Environment Variables

Create a `.env` file in the `web/` directory:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

---

## Project Structure

```
web/
├── accounts/            # Custom user model, register/login/logout
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── jobs/                # Job listings and applications
│   ├── models.py        # Job, JobApplication
│   ├── views.py
│   ├── forms.py         # JobApplicationForm
│   ├── admin.py
│   └── urls.py
├── templates/
│   ├── base.html
│   ├── accounts/
│   │   ├── login.html
│   │   └── register.html
│   └── jobs/
│       ├── job_list.html
│       ├── job_detail.html
│       ├── apply.html
│       └── application_success.html
├── media/               # Uploaded CVs
├── manage.py
└── settings.py
```

---

## URL Structure

| URL | View | Name |
|-----|------|------|
| `/` | Job list | `job-list` |
| `/jobs/<pk>/` | Job detail | `job-detail` |
| `/jobs/<pk>/apply/` | Apply form | `apply-job` |
| `/jobs/apply/success/` | Success page | `application-success` |
| `/accounts/register/` | Register | `register` |
| `/accounts/login/` | Login | `login` |
| `/accounts/logout/` | Logout | `logout` |

---

## Admin Panel

Visit `http://127.0.0.1:8000/admin` to:

- Add and manage job listings
- View all applications with applicant details
- Update application status directly from the list view

---

## License

MIT