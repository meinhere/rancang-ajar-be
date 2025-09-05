from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.database import get_db_session
from ..schemas import lesson_plans_schema
from ..services import lesson_plans_service

router = APIRouter()

@router.post("/", response_model=lesson_plans_schema.RPPResponse, status_code=status.HTTP_201_CREATED)
async def create_new_rpp(
    rpp: lesson_plans_schema.RPPCreate,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Endpoint untuk membuat RPP baru.
    """
    return await lesson_plans_service.create_rpp(db=db, rpp=rpp)

@router.get("/{rpp_id}", response_model=lesson_plans_schema.RPPResponse)
async def read_rpp(
    rpp_id: int,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Endpoint untuk membaca RPP berdasarkan ID.
    """
    db_rpp = await lesson_plans_service.get_rpp_by_id(db=db, rpp_id=rpp_id)
    if db_rpp is None:
        raise HTTPException(status_code=404, detail="RPP not found")
    return db_rpp
