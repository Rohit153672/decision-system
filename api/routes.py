from fastapi import APIRouter
from sqlalchemy.orm import Session
import uuid

from models.database import SessionLocal
from models.models import WorkflowRequest, StateHistory, AuditLog
from models.schemas import WorkflowRequestSchema

from engine.state_machine import StateMachine
from services.idempotency_service import check_duplicate

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/workflow")

def execute_workflow(request: WorkflowRequestSchema):

    db: Session = next(get_db())

    request_id = request.request_id or str(uuid.uuid4())

    duplicate = check_duplicate(db, request_id)

    if duplicate:

        return {
            "request_id": request_id,
            "state": duplicate.current_state,
            "message": "Duplicate request"
        }

    machine = StateMachine(request.workflow_type)

    decision, rule, trace = machine.run(request.data)


    workflow = WorkflowRequest(
        request_id=request_id,
        workflow_type=request.workflow_type,
        current_state=decision,
        input_data=request.data
    )

    db.add(workflow)


    for from_state, to_state in trace:

        history = StateHistory(
            request_id=request_id,
            from_state=from_state,
            to_state=to_state
        )

        db.add(history)


    audit = AuditLog(
        request_id=request_id,
        rule_name=rule,
        decision=decision
    )

    db.add(audit)

    db.commit()

    return {

        "request_id": request_id,
        "decision": decision,
        "rule_triggered": rule,
        "state_trace": trace

    }