# app/api/routes/notes.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.api.deps import get_session, get_current_user
from app.schemas.note import NoteCreate, NoteRead
from app.models.note import Note
from app.models.user import User

router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("", response_model=NoteRead, status_code=201)
async def create_note(
    payload: NoteCreate,
    session: AsyncSession = Depends(get_session),
    user: User = Depends(get_current_user),
):
    note = Note(title=payload.title, body=payload.body, owner_id=user.id)
    session.add(note)
    await session.commit()
    await session.refresh(note)
    return note

@router.get("", response_model=list[NoteRead])
async def list_my_notes(
    session: AsyncSession = Depends(get_session),
    user: User = Depends(get_current_user),
):
    res = await session.execute(
        select(Note).where(Note.owner_id == user.id).order_by(Note.id.desc())
    )
    return list(res.scalars())
