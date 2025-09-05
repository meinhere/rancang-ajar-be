from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.lesson_plans_model import LessonPlans as RPP
from ..schemas.lesson_plans_schema import LessonPlansCreate as RPPCreate

async def create_rpp(db: AsyncSession, rpp: RPPCreate) -> RPP:
    """
    Membuat RPP baru di database.
    """
    db_rpp = RPP(
        title=rpp.title,
        subject=rpp.subject,
        topic=rpp.topic
    )
    db.add(db_rpp)
    await db.commit()
    await db.refresh(db_rpp)
    return db_rpp

async def get_rpp_by_id(db: AsyncSession, rpp_id: int) -> RPP | None:
    """
    Mengambil satu RPP berdasarkan ID.
    """
    result = await db.execute(select(RPP).filter(RPP.id == rpp_id))
    return result.scalars().first()
