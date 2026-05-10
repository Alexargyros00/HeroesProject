from fastapi import APIRouter, HTTPException, status, Path
from dependencies import CurrentUser, CurrentAdmin
from db import SessionDep
from models.hero import Hero
from models.mission import Mission
from schemas.hero import HeroCreate, HeroResponse, HeroUpdate
from sqlmodel import select

router = APIRouter(prefix="/heroes", tags=["heroes"])


@router.get("", response_model=list[HeroResponse])
def list_heroes(session: SessionDep, skip: int = 0, limit: int = 20):
    """List heroes with pagination. Public access."""
    heroes = session.exec(select(Hero).offset(skip).limit(limit)).all()
    return heroes


@router.post("", response_model=HeroResponse, status_code=status.HTTP_201_CREATED)
def create_hero(data: HeroCreate, session: SessionDep, user: CurrentUser):
    """Create a new hero. Requires authentication."""
    hero = Hero(**data.model_dump())
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@router.get("/{hero_id}", response_model=HeroResponse)
def get_hero(session: SessionDep, hero_id: int = Path(ge=0)):
    """Get a single hero by ID. Public access."""
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Hero not found")
    return hero


@router.patch("/{hero_id}", response_model=HeroResponse)
def update_hero(
    patch: HeroUpdate,
    session: SessionDep,
    user: CurrentUser,
    hero_id: int = Path(ge=0)
):
    """
    Partial update: only provided fields are changed.
    Requires authentication.
    """
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Hero not found")
    for field, value in patch.model_dump(exclude_unset=True).items():
        setattr(hero, field, value)
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@router.delete("/{hero_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hero(session: SessionDep, user: CurrentAdmin, hero_id: int = Path(ge=0)):
    """Delete a hero. Requires authentication."""
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Hero not found")
    mission = session.exec(select(Mission).where(Mission.hero_id == hero_id)).first()
    if mission:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            "Cannot delete hero assigned to a mission",
        )
    session.delete(hero)
    session.commit()