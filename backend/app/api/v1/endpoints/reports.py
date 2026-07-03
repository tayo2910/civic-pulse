from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.report import Report
from app.schemas.report import ReportCreate, ReportUpdate, ReportOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/reports", tags=["reports"])
crud = CRUDBase(Report, ReportCreate, ReportUpdate, ReportOut)


@router.get("", response_model=list[ReportOut])
def list_reports(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=ReportOut)
def get_report(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=ReportOut, status_code=201)
def create_report(data: ReportCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data, generated_by=current_user.id)


@router.put("/{id}", response_model=ReportOut)
def update_report(id: UUID, data: ReportUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_report(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
