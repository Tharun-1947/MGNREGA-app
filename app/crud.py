from sqlalchemy.orm import Session
from . import models


def get_districts_by_state(db: Session, state: str):
    return db.query(models.District).filter(models.District.state == state).all()


def get_metrics(db: Session, district_id: int, months: int = 12):
    q = db.query(models.MonthlyMetric).filter(models.MonthlyMetric.district_id == district_id)
    q = q.order_by(models.MonthlyMetric.year.desc(), models.MonthlyMetric.month.desc()).limit(months)
    return q.all()


def upsert_district(db: Session, state: str, code: str, name: str):
    d = db.query(models.District).filter(models.District.district_code == code).first()
    if not d:
        d = models.District(state=state, district_code=code, district_name=name)
        db.add(d)
        db.commit()
        db.refresh(d)
    return d


def upsert_monthly_metric(db: Session, district_id: int, year: int, month: int, payload: dict):
    m = db.query(models.MonthlyMetric).filter_by(
        district_id=district_id, year=year, month=month
    ).first()

    if not m:
        m = models.MonthlyMetric(district_id=district_id, year=year, month=month)

    m.jobs_generated = payload.get('jobs_generated')
    m.persons_paid = payload.get('persons_paid')
    m.amount_spent = payload.get('amount_spent')
    m.mandays_generated = payload.get('mandays_generated')

    db.add(m)
    db.commit()
    return m
