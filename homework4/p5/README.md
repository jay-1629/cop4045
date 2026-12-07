# Commonplace Comment Board

A small Flask and Jinja2 comment board. Comments are stored in SQLite in the app's `instance` folder and remain available after restarting the app.

## Run

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open <http://127.0.0.1:5000>.

## Test

```powershell
py -m unittest discover -s tests -v
```

Search matches comment text and author names, without treating `%` and `_` as wildcards. 