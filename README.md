# Sales Visual Analysis

A Django web application for presenting an exploratory analysis of supermarket sales data. It brings the project report, chart gallery, key findings, business questions, and recommendations together in one site.

## Project features

- Project overview, dataset description, and data-cleaning report
- Sales visualisation gallery, organised by analysis section, with individual chart pages and interpretations
- Homepage metrics and featured visualisations
- Key insights, business intelligence questions, recommendations, and conclusion pages
- Django admin for managing the report content, metrics, visualisations, and uploaded chart images

The dataset fields described by the project include invoice ID, branch, city, customer type, gender, product line, unit price, quantity, tax, sales, date, time, payment, cost of goods sold, gross margin, gross income, and rating.

## Tech stack

- Python
- Django
- SQLite for local development
- HTML, CSS, and JavaScript

## Getting started

### Requirements

Install Python and pip. This project uses Django and Django's `ImageField`; install Pillow for image support.

### Install and run locally

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/data-xx/sales-visual-analysis.git
   cd sales-visual-analysis
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install Django Pillow
   ```

4. Apply database migrations and create an admin account:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Visit `http://127.0.0.1:8000/` for the site, or `http://127.0.0.1:8000/admin/` to add content.

## Adding project content

The application stores its content in the database. Sign in to Django admin and add analysis sections, visualisations, homepage metrics, report sections, insights, business questions, and recommendations. Upload chart images with visualisation records; uploaded media is stored under the configured media directory during development.

## Main pages

| Page | URL |
| --- | --- |
| Home | `/` |
| Project overview | `/overview/` |
| Data cleaning | `/data-cleaning/` |
| Analysis gallery | `/analysis/` |
| Key insights | `/insights/` |
| Business questions | `/questions/` |
| Recommendations | `/recommendations/` |
| Conclusion | `/conclusion/` |
| Django admin | `/admin/` |

## Project structure

```text
.
├── config/        # Django project settings and URL configuration
├── portfolio/     # Models, views, and routes for the analysis site
├── templates/     # Django HTML templates
├── static/        # CSS and JavaScript assets
├── media/         # Uploaded chart and report images
└── manage.py      # Django management commands
```

## Development notes

- The default configuration uses SQLite (`db.sqlite3`), which is ignored by Git.
- The current settings are intended for local development. Before deploying, configure a secure `SECRET_KEY`, set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use appropriate production settings for static and uploaded media files.
- No dependency lockfile or dataset-loading script is currently included; install the dependencies above and enter project content through Django admin.
