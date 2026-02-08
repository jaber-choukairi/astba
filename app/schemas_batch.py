from pydantic import BaseModel
from typing import List, Optional

class PresenceBatchItem(BaseModel):
    inscription_id: int
    present: bool
    rattrapage: bool = False
    commentaire: Optional[str] = None

class PresenceBatchRequest(BaseModel):
    seance_id: int
    presences: List[PresenceBatchItem]
