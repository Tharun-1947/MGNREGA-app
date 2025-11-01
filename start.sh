#!/usr/bin/env bash
set -e
source venv/bin/activate
export DATABASE_URL=mysql+pymysql://mgnrega:Tharun@1947@localhost/mgnrega
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload