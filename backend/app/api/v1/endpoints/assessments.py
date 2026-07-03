from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.assessment import Assessment
from app.schemas.assessment import AssessmentCreate, AssessmentUpdate, AssessmentOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/assessments", tags=["assessments"])
crud = CRUDBase(Assessment, AssessmentCreate, AssessmentUpdate, AssessmentOut)


@router.get("", response_model=list[AssessmentOut])
def list_assessments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=AssessmentOut)
def get_assessment(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=AssessmentOut, status_code=201)
def create_assessment(data: AssessmentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data)


@router.put("/{id}", response_model=AssessmentOut)
def update_assessment(id: UUID, data: AssessmentUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_assessment(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
