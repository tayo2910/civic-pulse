from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.beneficiary import Beneficiary
from app.schemas.beneficiary import BeneficiaryCreate, BeneficiaryUpdate, BeneficiaryOut
from app.services.crud_base import CRUDBase

router = APIRouter(prefix="/beneficiaries", tags=["beneficiaries"])
crud = CRUDBase(Beneficiary, BeneficiaryCreate, BeneficiaryUpdate, BeneficiaryOut)


@router.get("", response_model=list[BeneficiaryOut])
def list_beneficiaries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.list(db, skip, limit)


@router.get("/{id}", response_model=BeneficiaryOut)
def get_beneficiary(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.get(db, id)


@router.post("", response_model=BeneficiaryOut, status_code=201)
def create_beneficiary(data: BeneficiaryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.create(db, data, created_by=current_user.id)


@router.put("/{id}", response_model=BeneficiaryOut)
def update_beneficiary(id: UUID, data: BeneficiaryUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.update(db, id, data)


@router.delete("/{id}")
def delete_beneficiary(id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.delete(db, id)
