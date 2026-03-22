# Meeting routes handle MOM uploads, meeting retrieval, and task creation from parsed documents.
import logging
from datetime import date
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import Meeting, Task
from ..schemas import MeetingCreate, MeetingRead, ParsePreviewResponse, ParseTaskPreview, TaskRead, UploadMomResponse
from ..services.mom_parser import EXPECTED_HEADERS, parse_mom_document

logger = logging.getLogger(__name__)
router = APIRouter(prefix='/meetings', tags=['meetings'])
upload_router = APIRouter(tags=['meetings'])
UPLOAD_DIR = Path('backend/uploads')


def _parse_optional_date(value: str | None) -> date | None:
    if value is None:
        return None
    return date.fromisoformat(value)


@router.get('/', response_model=list[MeetingRead])
def list_meetings(skip: int = Query(default=0, ge=0), limit: int = Query(default=20, ge=1, le=100), db: Session = Depends(get_db)) -> list[Meeting]:
    return db.query(Meeting).options(selectinload(Meeting.tasks)).order_by(Meeting.created_at.desc()).offset(skip).limit(limit).all()


@router.get('/{meeting_id}', response_model=MeetingRead)
def get_meeting(meeting_id: int, db: Session = Depends(get_db)) -> Meeting:
    meeting = db.query(Meeting).options(selectinload(Meeting.tasks)).filter(Meeting.id == meeting_id).first()
    if meeting is None:
        raise HTTPException(status_code=404, detail='Meeting not found')
    return meeting


@router.get('/{meeting_id}/tasks', response_model=list[TaskRead])
def list_meeting_tasks(meeting_id: int, skip: int = Query(default=0, ge=0), limit: int = Query(default=20, ge=1, le=100), db: Session = Depends(get_db)) -> list[Task]:
    meeting = db.query(Meeting.id).filter(Meeting.id == meeting_id).first()
    if meeting is None:
        raise HTTPException(status_code=404, detail='Meeting not found')
    return db.query(Task).filter(Task.meeting_id == meeting_id).order_by(Task.created_at.desc()).offset(skip).limit(limit).all()


@router.post('/', response_model=MeetingRead, status_code=201)
def create_meeting(payload: MeetingCreate, db: Session = Depends(get_db)) -> Meeting:
    meeting = Meeting(title=payload.title, venue=payload.venue, meeting_date=payload.meeting_date, reference_no=payload.reference_no, mom_file_url=payload.mom_file_url)
    db.add(meeting)
    db.flush()
    for task_payload in payload.tasks:
        db.add(Task(meeting_id=meeting.id, agenda_no=str(task_payload.agenda_no) if task_payload.agenda_no is not None else None, task_description=task_payload.task_description, assigned_to=task_payload.assigned_to, deadline=task_payload.deadline, follow_up_by=task_payload.follow_up_by, completed_on=task_payload.completed_on, status=task_payload.status))
    db.commit()
    db.refresh(meeting)
    return meeting


@router.post('/parse-preview', response_model=ParsePreviewResponse)
async def parse_preview(file: UploadFile) -> ParsePreviewResponse:
    if not file.filename or not file.filename.lower().endswith('.docx'):
        raise HTTPException(status_code=400, detail='Only .docx files are supported')
    contents = await file.read()
    try:
        parsed_tasks = parse_mom_document(contents)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return ParsePreviewResponse(detected_headers=EXPECTED_HEADERS, tasks=[ParseTaskPreview(**task) for task in parsed_tasks])


@upload_router.post('/upload-mom', response_model=UploadMomResponse, status_code=201)
async def upload_mom(file: UploadFile, db: Session = Depends(get_db)) -> UploadMomResponse:
    if not file.filename or not file.filename.lower().endswith('.docx'):
        logger.warning('Rejected upload with invalid file type: %s', file.filename)
        raise HTTPException(status_code=400, detail='Only .docx files are supported')
    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail='Uploaded file is empty')
    try:
        parsed_tasks = parse_mom_document(contents)
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        saved_name = f'{uuid4().hex}_{Path(file.filename).name}'
        saved_path = UPLOAD_DIR / saved_name
        saved_path.write_bytes(contents)
        logger.info('Saved MOM file to %s', saved_path)
        meeting = Meeting(title=Path(file.filename).stem, venue=None, meeting_date=date.today(), reference_no=None, mom_file_url=str(saved_path))
        db.add(meeting)
        db.flush()
        for parsed_task in parsed_tasks:
            db.add(Task(meeting_id=meeting.id, agenda_no=str(parsed_task['agenda_no']) if parsed_task['agenda_no'] is not None else None, task_description=str(parsed_task['task_description'] or ''), assigned_to=parsed_task['assigned_to'], deadline=_parse_optional_date(parsed_task['deadline'] if isinstance(parsed_task['deadline'], str) else None), follow_up_by=parsed_task['follow_up_by'], completed_on=_parse_optional_date(parsed_task['completed_on'] if isinstance(parsed_task['completed_on'], str) else None), status=str(parsed_task['status'])))
        db.commit()
        logger.info('Created meeting %s with %s tasks', meeting.id, len(parsed_tasks))
        return UploadMomResponse(meeting_id=meeting.id, tasks_created=len(parsed_tasks))
    except ValueError as exc:
        db.rollback()
        logger.exception('Failed to parse MOM file: %s', file.filename)
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception('Database error while uploading MOM file: %s', file.filename)
        raise HTTPException(status_code=500, detail='Failed to save MOM data') from exc
    except Exception as exc:
        db.rollback()
        logger.exception('Unexpected error while uploading MOM file: %s', file.filename)
        raise HTTPException(status_code=500, detail='Unexpected error while processing MOM document') from exc
