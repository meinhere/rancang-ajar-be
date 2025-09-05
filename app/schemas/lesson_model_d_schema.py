from pydantic import BaseModel, Field

class LessonModelDSchema(BaseModel):
    lesson_model_h_id: int = Field(..., description="ID model pelajaran header")
    lesson_model_id: int = Field(..., description="ID model pelajaran")
