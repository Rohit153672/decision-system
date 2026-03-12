from pydantic import BaseModel
from typing import Optional, Dict


class WorkflowRequestSchema(BaseModel):

    request_id: Optional[str] = None
    workflow_type: str
    data: Dict