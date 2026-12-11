# Django Sales Dashboard

A Django web app that reads an existing SQLite sales database (customers, orders and order items) and shows it as a dashboard.

- Maps three existing tables to Django models with `managed = False`, so Django reads the schema without changing it
- Models the relationships with foreign keys (customer → orders → order items)
- Uses `select_related` to load related rows in one query instead of one query per row
- Computes each line total in the model (`quantity × price`)
- Renders the tables in a Django template with empty-state handling

The included `sales.db` holds sample data only.

## Run

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

For anything beyond local use, set `DJANGO_SECRET_KEY` and set `DJANGO_DEBUG=False`.
