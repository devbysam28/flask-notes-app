# Notes App

A clean, beginner-friendly, and professional personal notes management application built with **Python Flask** and **SQLite**. This application features a modern, responsive dashboard interface designed specifically for a developer portfolio.

## 🚀 Features

- **Create, Edit, and Delete Notes:** Complete CRUD cycle with user confirmation safeguards on deletions.
- **Pin Notes:** Keep important notes fixed at the top of your dashboard.
- **Favorite Notes:** Highlighting special notes for easy categorization.
- **Live Search:** Quickly look up specific entries matching titles or descriptions.
- **Timestamps:** Automatic logging of `Created Date` and `Updated Date` metrics.
- **Responsive Web Design:** Beautifully scales to desktop, tablet, and mobile viewing environments.
- **Empty States:** Interactive views designed for zero-search or blank app conditions.

## 🛠️ Tech Stack

- **Backend:** Python (Flask), Flask-SQLAlchemy (ORM)
- **Database:** SQLite3
- **Frontend:** Semantic HTML5, Custom CSS3 Grid/Flexbox Layouts, Vanilla JavaScript, FontAwesome Icons

## 📂 Project Structure

```text
notes_app/
│
├── app/
│   ├── __init__.py          # App Factory & DB Setup
│   ├── models.py            # SQLite DB Schema Definition
│   ├── routes.py            # Route Controllers (CRUD, Toggle Actions)
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Responsive CSS Framework & Theme Layout
│   │   └── js/
│   │       └── main.js      # Flash Alert timers & native confirmations
│   │
│   └── templates/
│       ├── base.html        # Shared Core Architecture Layout
│       ├── dashboard.html   # Main Grid Dashboard Layout
│       └── note_form.html   # Form Workspace for Creates/Edits
│
├── .gitignore               # Excludes system and local DB files from Git
├── README.md                # Project Guide
├── requirements.txt         # Application Dependencies
└── run.py                   # Development Entry Point