from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.case import Case
from app.schemas.case import CaseCreate, CaseUpdate, CaseOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/cases", tags=["cases"])
crud = CRUDBase(Case, CaseCreate, CaseUpdate, CaseOut)


@router.get("", response_model=list[CaseOut])
def list_cases(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=CaseOut)
def get_case(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=CaseOut, status_code=201)
def create_case(data: CaseCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data)


@router.put("/{id}", response_model=CaseOut)
def update_case(id: UUID, data: CaseUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_case(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
