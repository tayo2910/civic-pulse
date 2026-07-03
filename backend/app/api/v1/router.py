from fastapi import APIRouter
from app.api.v1.endpoints import auth, beneficiaries, projects, activities, assessments, cases, indicators, reports, uploads

router = APIRouter(prefix="/api/v1")
router.include_router(auth.router)
router.include_router(beneficiaries.router)
router.include_router(projects.router)
router.include_router(activities.router)
router.include_router(assessments.router)
router.include_router(cases.router)
router.include_router(indicators.router)
router.include_router(reports.router)
router.include_router(uploads.router)
