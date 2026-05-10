from pydantic import BaseModel, Field


class HeroCreate(BaseModel):
    """Schema for creating a new hero."""
    name: str = Field(min_length=3)
    power: str = Field(min_length=3)
    
class HeroUpdate(BaseModel):
    """Schema for partial hero updates. All fields optional."""
    name: str | None = None
    power: str | None = None
    level: int | None = Field(default=1)
    
class HeroResponse(BaseModel):
    """Schema for hero responses."""
    id: int
    name: str
    power: str
    level: int
    active: bool