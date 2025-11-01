import os
import httpx
from dotenv import load_dotenv
from app.database import SessionLocal
from app import crud

# Load environment variables
load_dotenv()

API_URL = os.getenv('API_URL')
STATE = os.getenv('STATE', 'Maharashtra')

if not API_URL:
    raise RuntimeError('Set API_URL in environment')


def normalize(rec):
    """
    Map actual API fields to our fields. 
    Edit these keys based on the real dataset.
    """
    return {
        'district_code': rec.get('district_code') or rec.get('district'),
        'district_name': rec.get('district_name') or rec.get('district_name'),
        'year': int(rec.get('year', 0)),
        'month': int(rec.get('month', 0)),
        'jobs_generated': int(rec.get('jobs_generated') or 0),
        'persons_paid': int(rec.get('persons_paid') or 0),
        'amount_spent': float(rec.get('amount_spent') or 0),
        'mandays_generated': int(rec.get('mandays_generated') or 0)
    }


def fetch_and_store(state=STATE):
    session = SessionLocal()
    try:
        resp = httpx.get(API_URL, params={'state': state, '$limit': 50000}, timeout=30.0)
        resp.raise_for_status()
        rows = resp.json()
    except Exception as e:
        print('API fetch error:', e)
        return

    for rec in rows:
        data = normalize(rec)
        code = data.get('district_code')
        if not code:
            continue

        # Upsert district and metrics
        d = crud.upsert_district(session, state, code, data.get('district_name'))
        crud.upsert_monthly_metric(session, d.id, data['year'], data['month'], {
            'jobs_generated': data['jobs_generated'],
            'persons_paid': data['persons_paid'],
            'amount_spent': data['amount_spent'],
            'mandays_generated': data['mandays_generated']
        })

    session.close()
    print('Fetch complete')


if __name__ == '__main__':
    fetch_and_store()
