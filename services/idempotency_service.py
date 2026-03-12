from models.models import WorkflowRequest


def check_duplicate(db, request_id):

    existing = db.query(WorkflowRequest).filter(
        WorkflowRequest.request_id == request_id
    ).first()

    return existing