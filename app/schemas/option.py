
from pydantic import BaseModel, ConfigDict


class OptionPublic(BaseModel):
    id: int
    question_id: int
    text: str

    model_config = ConfigDict(from_attributes=True)
