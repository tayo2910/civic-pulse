from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/projects", tags=["projects"])
crud = CRUDBase(Project, ProjectCreate, ProjectUpdate, ProjectOut)


@router.get("", response_model=list[ProjectOut])
def list_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=ProjectOut)
def get_project(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=ProjectOut, status_code=201)
def create_project(data: ProjectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data)


@router.put("/{id}", response_model=ProjectOut)
def update_project(id: UUID, data: ProjectUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_project(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
