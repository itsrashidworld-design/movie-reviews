Movie Review Django App

Summary
- Simple Django project for adding and viewing movie reviews.

Requirements
- Python 3.8+
- See `requirements.txt` for project dependencies

Quick Setup
1. Create and activate a virtual environment (PowerShell):
	```powershell
	python -m venv venv
	.\venv\Scripts\Activate
	```
2. Install dependencies:
	```powershell
	pip install -r requirements.txt
	```
3. Apply migrations:
	```powershell
	python manage.py migrate
	```
4. (Optional) Create a superuser:
	```powershell
	python manage.py createsuperuser
	```

Run
- Start the development server:
  ```powershell
  python manage.py runserver
  ```
- Open http://127.0.0.1:8000/ in your browser.

Sample Data
- A helper script to populate sample data is available at `scripts/create_sample_data.py`.
  Run it with:
  ```powershell
  python scripts\create_sample_data.py
  ```

Project Layout (key files)
- `manage.py` — Django CLI entry
- `moviereview/` — project settings and WSGI
- `reviews/` — app containing models, views, templates, and admin
- `templates/reviews/` — HTML templates (movie list, detail, forms)

Notes
- Database: `db.sqlite3` (created after running migrations)
- If you add dependencies, update `requirements.txt` with `pip freeze > requirements.txt`

Next steps
- I can add usage examples, screenshots, or CI instructions if you want.
