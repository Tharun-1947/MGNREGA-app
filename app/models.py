from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey,TIMESTAMP, func
Base = declarative_base()
class District(Base):
    __tablename__ = 'districts'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    state = Column(String(100), nullable=False)
    district_code = Column(String(100), unique=True, nullable=False)
    district_name = Column(String(255), nullable=False)
    metrics = relationship('MonthlyMetric', back_populates='district',cascade='all, delete-orphan')
class MonthlyMetric(Base):
    __tablename__ = 'monthly_metrics'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    district_id = Column(Integer, ForeignKey('districts.id'))
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    jobs_generated = Column(Integer)
    persons_paid = Column(Integer)
    amount_spent = Column(Numeric(15,2))
    mandays_generated = Column(Integer)
    created_at = Column(TIMESTAMP, server_default=func.now())
    district = relationship('District', back_populates='metrics')
