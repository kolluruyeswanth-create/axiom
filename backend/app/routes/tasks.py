# Task routes expose listing and status update operations used by the dashboard and follow-up workflow.
from fastapi import APIRouter, Depends, HTTPException, Query 
from sqlalchemy.orm import Session 
 
from ..database import get_db 
from ..models import Task 
from ..schemas import TaskCreate, TaskRead, TaskUpdate, TaskUpdatePut 
 
router = APIRouter(prefix='/tasks', tags=['tasks']) 
 
 
@router.get('/', response_model=list[TaskRead]) 
def list_tasks(skip: int = Query(default=0, ge=0), limit: int = Query(default=20, ge=1, le=100), db: Session = Depends(get_db)) -> list[Task]: 
    return db.query(Task).order_by(Task.created_at.desc()).offset(skip).limit(limit).all() 
 
 
@router.get('/{task_id}', response_model=TaskRead) 
def get_task(task_id: int, db: Session = Depends(get_db)) -> Task: 
    task = db.query(Task).filter(Task.id == task_id).first() 
    if task is None: 
        raise HTTPException(status_code=404, detail='Task not found') 
    return task 
 
 
@router.post('/', response_model=TaskRead, status_code=201) 
def create_task(payload: TaskCreate, db: Session = Depends(get_db)) -> Task: 
    task = Task(**payload.model_dump()) 
    db.add(task) 
    db.commit() 
    db.refresh(task) 
    return task 
 
 
@router.patch('/{task_id}', response_model=TaskRead) 
def update_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)) -> Task: 
    task = db.query(Task).filter(Task.id == task_id).first() 
    if task is None: 
        raise HTTPException(status_code=404, detail='Task not found') 
    updates = payload.model_dump(exclude_unset=True) 
    for field, value in updates.items(): 
        setattr(task, field, value) 
    db.commit() 
    db.refresh(task) 
    return task 
 
 
@router.put('/{task_id}', response_model=TaskRead) 
def replace_task_status(task_id: int, payload: TaskUpdatePut, db: Session = Depends(get_db)) -> Task: 
    task = db.query(Task).filter(Task.id == task_id).first() 
    if task is None: 
        raise HTTPException(status_code=404, detail='Task not found') 
    task.status = payload.status 
    task.completed_on = payload.completed_on 
    db.commit() 
    db.refresh(task) 
    return task
