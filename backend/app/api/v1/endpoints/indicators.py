from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.indicator import Indicator
from app.schemas.indicator import IndicatorCreate, IndicatorUpdate, IndicatorOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/indicators", tags=["indicators"])
crud = CRUDBase(Indicator, IndicatorCreate, IndicatorUpdate, IndicatorOut)


@router.get("", response_model=list[IndicatorOut])
def list_indicators(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=IndicatorOut)
def get_indicator(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=IndicatorOut, status_code=201)
def create_indicator(data: IndicatorCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data)


@router.put("/{id}", response_model=IndicatorOut)
def update_indicator(id: UUID, data: IndicatorUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_indicator(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
