from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Index
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class TrafficIncident(Base):
    __tablename__ = 'traffic_incidents'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    incident_id = Column(String(64), unique=True, index=True, nullable=False)
    icon_category = Column(Integer, index=True)
    magnitude_of_delay = Column(Integer)
    delay_seconds = Column(Integer)
    delay_minutes = Column(Float)
    length_meters = Column(Float)
    length_km = Column(Float)
    from_location = Column(String(255))
    to_location = Column(String(255))
    road_numbers = Column(JSON)
    event_description = Column(String(500))
    event_code = Column(Integer)
    start_time = Column(DateTime, nullable=True)
    end_time = Column(DateTime, nullable=True)
    coordinates = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_incident_category_created', 'icon_category', 'created_at'),
        Index('idx_incident_location', 'from_location', 'to_location'),
    )
    
    def __repr__(self):
        return f"<TrafficIncident {self.incident_id}: {self.from_location} to {self.to_location}>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'incident_id': self.incident_id,
            'icon_category': self.icon_category,
            'magnitude_of_delay': self.magnitude_of_delay,
            'delay_minutes': self.delay_minutes,
            'length_km': self.length_km,
            'from_location': self.from_location,
            'to_location': self.to_location,
            'event_description': self.event_description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


class TrafficSnapshot(Base):
    __tablename__ = 'traffic_snapshots'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True, nullable=False)
    bbox_sw_lat = Column(Float, nullable=False)
    bbox_sw_lon = Column(Float, nullable=False)
    bbox_ne_lat = Column(Float, nullable=False)
    bbox_ne_lon = Column(Float, nullable=False)
    total_incidents = Column(Integer, default=0)
    incident_categories = Column(JSON)
    average_delay = Column(Float)
    total_delay = Column(Integer)
    raw_response = Column(JSON)
    
    __table_args__ = (
        Index('idx_snapshot_timestamp', 'timestamp'),
    )
    
    def __repr__(self):
        return f"<TrafficSnapshot {self.timestamp}: {self.total_incidents} incidents>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'total_incidents': self.total_incidents,
            'incident_categories': self.incident_categories,
            'average_delay': self.average_delay,
            'total_delay': self.total_delay,
        }