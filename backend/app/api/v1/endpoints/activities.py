from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.activity import Activity
from app.schemas.activity import ActivityCreate, ActivityUpdate, ActivityOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/activities", tags=["activities"])
crud = CRUDBase(Activity, ActivityCreate, ActivityUpdate, ActivityOut)


@router.get("", response_model=list[ActivityOut])
def list_activities(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=ActivityOut)
def get_activity(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=ActivityOut, status_code=201)
def create_activity(data: ActivityCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data)


@router.put("/{id}", response_model=ActivityOut)
def update_activity(id: UUID, data: ActivityUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_activity(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
