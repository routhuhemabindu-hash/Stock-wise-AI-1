StockWise AI
============
frontend/index.html    Screens, styles, forecasting and all page logic
backend/app.py         Flask server and API
database/database.py   SQLite read and write code
database/schema.sql    Table definitions
database/stockwise.db  Created on first run
requirements.txt       Python packages

Run (Windows, inside the StockWiseAI folder)
  py -m venv .venv
  .venv\Scripts\activate
  py -m pip install -r requirements.txt
  py backend\app.py
Open http://127.0.0.1:5000

To keep old data, copy your old stockwise.db into the database folder.
There is no login. debug=True is for local testing only.
