import os
from fastapi import FastAPI, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from dotenv import load_dotenv

from .database import SessionLocal, engine
from . import models, crud
from .api_reverse import router as reverse_router

# Load environment variables
load_dotenv()

# Create all database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title='MGNREGA District Viewer')

# Mount static directory
app.mount('/static', StaticFiles(directory='static'), name='static')

# Include API router
app.include_router(reverse_router, prefix='/api')


# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Serve index page
@app.get('/', response_class=HTMLResponse)
def index():
    with open('static/index.html', 'r', encoding='utf-8') as f:
        return HTMLResponse(f.read())


# API: Get all districts by state
@app.get('/api/districts')
def api_districts(
    state: str = os.getenv('STATE', 'Maharashtra'),
    db: Session = Depends(get_db)
):
    rows = crud.get_districts_by_state(db, state)
    return JSONResponse([
        {'id': r.id, 'name': r.district_name, 'code': r.district_code}
        for r in rows
    ])


# API: Get metrics by district
@app.get('/api/metrics/{district_id}')
def api_metrics(district_id: int, months: int = 12, db: Session = Depends(get_db)):
    rows = crud.get_metrics(db, district_id, months)
    result = []
    for m in rows[::-1]:  # earliest → latest
        result.append({
            'year': m.year,
            'month': m.month,
            'jobs_generated': m.jobs_generated or 0,
            'persons_paid': m.persons_paid or 0,
            'amount_spent': float(m.amount_spent or 0),
            'mandays_generated': m.mandays_generated or 0
        })
    return JSONResponse(result)
