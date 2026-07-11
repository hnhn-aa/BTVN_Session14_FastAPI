from pydantic import BaseModel, Field

class TeamCreate(BaseModel):
    country_name: str = Field(..., min_length = 1, max_length = 50)
    coach_name: str = Field(..., min_length = 1, max_length = 50)
    group_name: str = Field(..., min_length = 1, max_length = 50)
    points: int = Field(..., ge = 0)

class TeamUpdate(BaseModel):
    country_name: str = Field(..., min_length = 1, max_length = 50)
    coach_name: str = Field(..., min_length = 1, max_length = 50)
    group_name: str = Field(..., min_length = 1, max_length = 50)
    points: int = Field(..., ge = 0)

class TeamResponse(BaseModel):
    id: int
    country_name: str
    coach_name: str
    group_name: str
    points: int

    class Config:
        from_attributes = True