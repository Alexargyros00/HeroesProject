from pydantic import BaseModel, Field

class MissionCreate(BaseModel):
    """Schema for creating a new mission."""
    title: str = Field(min_length=5)
    difficulty: int = Field(ge=1, le=10)
    hero_id: int = Field(gt=0)

class MissionUpdate(BaseModel):
    """Schema for partial mission updates. All fields optional."""
    title: str | None = Field(default=None, min_length=5)
    difficulty: int | None = Field(default=None, ge=1, le=10)
    completed: bool | None = Field(default=False)
    hero_id: int | None = Field(default=None, gt=0)

class MissionResponse(BaseModel):
    """Schema for mission responses."""
    id: int
    title: str
    difficulty: int
    completed: bool
    hero_id: int