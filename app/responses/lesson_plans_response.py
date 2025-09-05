from pydantic import BaseModel, ConfigDict

# Skema untuk membaca data RPP (data untuk response)
class LessonPlansResponse(BaseModel):
    id: int
    title: str
    subject: str
    topic: str | None = None

    model_config = ConfigDict(from_attributes=True)
