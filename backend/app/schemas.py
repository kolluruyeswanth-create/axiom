# Pydantic schemas define the API contract so request and response shapes stay consistent.
from datetime import date, datetime 
 
from pydantic import BaseModel, ConfigDict, EmailStr, Field 
 
 
class DepartmentBase(BaseModel): 
    name: str 
    manager: str | None = None 
 
 
class DepartmentCreate(DepartmentBase): 
    pass 
 
 
class DepartmentRead(DepartmentBase): 
    id: int 
    created_at: datetime 
 
    model_config = ConfigDict(from_attributes=True) 
 
 
class UserBase(BaseModel): 
    name: str 
    email: EmailStr 
    department_id: int | None = None 
    role: str 
 
 
class UserCreate(UserBase): 
    pass 
 
 
class UserRead(UserBase): 
    id: int 
    created_at: datetime 
 
    model_config = ConfigDict(from_attributes=True) 
 
 
class TaskBase(BaseModel): 
    agenda_no: str | None = None 
    task_description: str 
    assigned_to: str | None = None 
    deadline: date | None = None 
    follow_up_by: str | None = None 
    completed_on: date | None = None 
    status: str = 'open' 
 
 
class TaskCreate(TaskBase): 
    meeting_id: int 
 
 
class TaskUpdate(BaseModel): 
    agenda_no: str | None = None 
    task_description: str | None = None 
    assigned_to: str | None = None 
    deadline: date | None = None 
    follow_up_by: str | None = None 
    completed_on: date | None = None 
    status: str | None = None 
 
 
class TaskRead(TaskBase): 
    id: int 
    meeting_id: int 
    created_at: datetime 
    updated_at: datetime | None = None 
 
    model_config = ConfigDict(from_attributes=True) 
 
 
class MeetingBase(BaseModel): 
    title: str 
    venue: str | None = None 
    meeting_date: date 
    reference_no: str | None = None 
    mom_file_url: str | None = None 
 
 
class MeetingCreate(MeetingBase): 
    tasks: list[TaskBase] = Field(default_factory=list) 
 
 
class MeetingRead(MeetingBase): 
    id: int 
    created_at: datetime 
    tasks: list[TaskRead] = Field(default_factory=list) 
 
    model_config = ConfigDict(from_attributes=True) 
 
 
class ParseTaskPreview(BaseModel): 
    agenda_no: int | str | None = None 
    task_description: str | None = None 
    assigned_to: str | None = None 
    deadline: str | None = None 
    follow_up_by: str | None = None 
    completed_on: str | None = None 
    status: str 
 
 
class ParsePreviewResponse(BaseModel): 
    detected_headers: list[str] 
    tasks: list[ParseTaskPreview]
 
 
class UploadMomResponse(BaseModel): 
    meeting_id: int 
    tasks_created: int 
 
 
class TaskUpdatePut(BaseModel): 
    status: str 

    completed_on: date | None = None
