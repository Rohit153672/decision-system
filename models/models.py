from sqlalchemy import Column, Integer, String, JSON, DateTime
from datetime import datetime
from .database import Base


class WorkflowRequest(Base):

    __tablename__ = "workflow_requests"

    id = Column(Integer, primary_key=True)
    request_id = Column(String, unique=True)
    workflow_type = Column(String)
    current_state = Column(String)
    input_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class StateHistory(Base):

    __tablename__ = "state_history"

    id = Column(Integer, primary_key=True)
    request_id = Column(String)
    from_state = Column(String)
    to_state = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)
    request_id = Column(String)
    rule_name = Column(String)
    decision = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)