from fastapi import APIRouter, HTTPException, status, Path
from dependencies import CurrentUser, CurrentAdmin
from db import SessionDep
from models.hero import Hero
from models.mission import Mission
from schemas.mission import MissionCreate, MissionResponse, MissionUpdate
from sqlmodel import select

router = APIRouter(prefix="/missions", tags=["missions"])

@router.get("", response_model=list[MissionResponse])
def list_missions(session: SessionDep, skip: int = 0, limit: int = 20):
    """List missions with pagination. Public access."""
    missions = session.exec(select(Mission).offset(skip).limit(limit)).all()
    return missions

@router.post("", response_model=MissionResponse, status_code=status.HTTP_201_CREATED)
def create_mission(data: MissionCreate, session: SessionDep, user: CurrentUser):
    """Create new mission. Requires authentication."""
    hero = session.get(Hero, data.hero_id)
    if not hero:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Hero not found")
    
    mission = Mission(**data.model_dump())
    session.add(mission)
    session.commit()
    session.refresh(mission)
    return mission

@router.get("/{mission_id}", response_model=MissionResponse)
def get_mission(session: SessionDep, mission_id: int = Path(ge=0)):
    """Get a single mission by ID. Public access."""
    mission = session.get(Mission, mission_id)
    if not mission:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Mission not found")
    return mission

@router.patch("/{mission_id}", response_model=MissionResponse)
def update_mission(patch: MissionUpdate, session: SessionDep, user: CurrentUser, mission_id: int=Path(ge=0)):
    """Partial update: only provided fields are changes. 
    if hero_id is provided, it must reference an existing hero.
    Requires authentication."""
    mission = session.get(Mission, mission_id)
    if not mission:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Mission not found")
    if patch.hero_id is not None:
        hero = session.get(Hero, patch.hero_id) 
        if not hero:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Hero not found")
    for field, value in patch.model_dump(exclude_unset=True).items():
        setattr(mission, field, value)
    
    session.add(mission)
    session.commit()
    session.refresh(mission)
    return mission
    
@router.delete("/{mission_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mission(session: SessionDep, user: CurrentAdmin, mission_id: int = Path(ge=0)):
    """Delete a mission. Requires admin privileges."""
    mission = session.get(Mission, mission_id)
    if not mission:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Mission not found")
    session.delete(mission)
    session.commit()