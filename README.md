# BAIS3300 Flask Assignment

A Flask web application built for the BAIS3300 course, demonstrating core web development concepts including templating, static files, and responsive design with Bootstrap.

**Authors:** Habib Saine & Sumika Thapa

---

## Features

- **Virtual Environment** — isolated Python dependencies via `venv`
- **Flask** — lightweight Python web framework with two routes (`/` and `/about`)
- **Jinja2 Templates** — `base.html` with `{% block %}` inheritance used across all pages
- **Bootstrap 5.3** — CDN-linked responsive styling
- **Responsive Navbar** — collapses to hamburger menu on mobile viewports
- **Static Files** — `static/css/` folder structure for custom stylesheets

## Project Structure

```
BAIS3300-Flask/
├── venv/                   # Virtual environment (not tracked)
├── static/
│   └── css/
│       └── stylesheet.css
├── templates/
│   ├── base.html           # Base template with navbar and Bootstrap
│   ├── index.html          # Home page
│   └── about.html          # About page
├── app.py                  # Flask app with routes
├── requirements.txt
└── .gitignore
```

## How to Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/hbsaine/-BAIS3300-Flask.git
cd -BAIS3300-Flask

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Flask server
python app.py
```

Then open your browser to: [http://127.0.0.1:5002](http://127.0.0.1:5002)

---

*BAIS3300 — Assignment submission, April 2026*
