from pathlib import Path 
 
def prepend_once(path_str, comment): 
    path = Path(path_str) 
    text = path.read_text(encoding='utf-8') 
    if not text.startswith(comment): 
        path.write_text(comment + text, encoding='utf-8') 
 
def replace_in_file(path_str, old, new): 
    path = Path(path_str) 
    text = path.read_text(encoding='utf-8') 
    if old in text: 
        path.write_text(text.replace(old, new), encoding='utf-8') 
 
py_comments = { 
    r'backend/app/config.py': '# Centralized settings live here so deployment values can be changed without touching business logic.\n', 
    r'backend/app/database.py': '# Database setup is isolated here so every route can share the same engine, session factory, and dependency.\n', 
    r'backend/app/main.py': '# FastAPI application startup, middleware, and router registration are defined here for one clear entry point.\n', 
    r'backend/app/models.py': '# SQLAlchemy models define the storage structure and relationships used by the MOM tracker.\n', 
    r'backend/app/schemas.py': '# Pydantic schemas define the API contract so request and response shapes stay consistent.\n', 
    r'backend/app/routes/meetings.py': '# Meeting routes handle MOM uploads, meeting retrieval, and task creation from parsed documents.\n', 
    r'backend/app/routes/tasks.py': '# Task routes expose listing and status update operations used by the dashboard and follow-up workflow.\n', 
    r'backend/app/routes/users.py': '# User routes are kept simple for now and support viewing and creating task owners.\n', 
    r'backend/app/services/mom_parser.py': '# The MOM parser converts the company Word template into structured task records for persistence.\n', 
    r'backend/tests/test_api.py': '# API tests validate the backend contract end-to-end with an isolated test database and upload folder.\n', 
    r'backend/tests/test_mom_parser.py': '# Parser tests protect the expected MOM table mapping and failure behavior.\n', 
} 
 
ts_comments = { 
    r'frontend/app/layout.tsx': '// The root layout keeps shared navigation in one place so every page looks and behaves consistently.\n', 
    r'frontend/app/page.tsx': '// The dashboard page aggregates summary data so management gets an at-a-glance operational view.\n', 
    r'frontend/app/meetings/page.tsx': '// The meetings page combines upload and list behavior because MOM upload is the primary entry point for new work.\n', 
    r'frontend/app/meetings/[id]/page.tsx': '// The meeting detail page shows tasks in meeting context so users can review one MOM at a time.\n', 
    r'frontend/app/tasks/page.tsx': '// The tasks page is the operational workbench for updating execution status.\n', 
    r'frontend/app/users/page.tsx': '// The users page exposes task owners and is reserved for future admin expansion.\n', 
    r'frontend/components/meeting-list.tsx': '// This reusable table keeps meeting list rendering consistent across dashboard and meetings pages.\n', 
    r'frontend/components/navbar.tsx': '// The navbar anchors the product identity so internal users always know which system they are using.\n', 
    r'frontend/components/page-shell.tsx': '// The page shell standardizes page headers so feature pages stay visually consistent.\n', 
    r'frontend/components/sidebar.tsx': '// The sidebar centralizes navigation links so new sections can be added in one place.\n', 
    r'frontend/components/status-badge.tsx': '// The status badge keeps task state coloring consistent everywhere tasks are shown.\n', 
    r'frontend/components/task-table.tsx': '// The task table handles task display and inline status updates because that is the main daily workflow.\n', 
    r'frontend/components/upload-mom-form.tsx': '// This form is isolated so MOM upload behavior can evolve without touching the meetings page layout.\n', 
    r'frontend/services/api.ts': '// API helpers keep backend calls in one place so endpoints and error handling stay easy to maintain.\n', 
    r'frontend/types/index.ts': '// Shared frontend types mirror backend responses so UI pages can use one consistent data shape.\n', 
}
 
for path_str, comment in py_comments.items(): 
    prepend_once(path_str, comment) 
 
for path_str, comment in ts_comments.items(): 
    prepend_once(path_str, comment) 
 
replace_in_file(r'backend/app/main.py', '@asynccontextmanager', '# Tables are created on startup for fast setup in development and early testing.\n@asynccontextmanager') 
replace_in_file(r'backend/app/main.py', 'app.add_middleware(', '# CORS stays open by default during internal rollout; production can tighten this with environment values.\napp.add_middleware(') 
replace_in_file(r'backend/app/database.py', \"database_url = settings.database_url\nconnect_args = {'check_same_thread': False} if database_url.startswith('sqlite') else {}\", \"# SQLite needs a thread flag for local development, while PostgreSQL does not.\ndatabase_url = settings.database_url\nconnect_args = {'check_same_thread': False} if database_url.startswith('sqlite') else {}\") 
replace_in_file(r'backend/app/database.py', 'def get_db():', '# This dependency gives each request its own session and guarantees cleanup afterwards.\ndef get_db():') 
replace_in_file(r'backend/app/models.py', 'class TimestampMixin:', '# Shared timestamps avoid repeating the same created_at definition across multiple tables.\nclass TimestampMixin:') 
replace_in_file(r'backend/app/models.py', \"    tasks: Mapped[list['Task']] = relationship(\", \"    # Tasks are deleted with the meeting so orphan action items are not left behind.\n    tasks: Mapped[list['Task']] = relationship(\") 
replace_in_file(r'backend/app/schemas.py', 'class TaskBase(BaseModel):', '# Base schemas are reused to keep create, read, and update payloads aligned.\nclass TaskBase(BaseModel):') 
replace_in_file(r'backend/app/routes/meetings.py', \"UPLOAD_DIR = Path('backend/uploads')\", \"# Uploaded MOM files are stored so the original document can be referenced later if needed.\nUPLOAD_DIR = Path('backend/uploads')\") 
replace_in_file(r'backend/app/routes/meetings.py', \"    meeting = Meeting(title=payload.title, venue=payload.venue, meeting_date=payload.meeting_date, reference_no=payload.reference_no, mom_file_url=payload.mom_file_url)\", \"    # The meeting must be flushed first so child tasks can safely reference its database id.\n    meeting = Meeting(title=payload.title, venue=payload.venue, meeting_date=payload.meeting_date, reference_no=payload.reference_no, mom_file_url=payload.mom_file_url)\") 
replace_in_file(r'backend/app/routes/meetings.py', '        parsed_tasks = parse_mom_document(contents)', '        # Parsing happens before any database write so invalid files fail cleanly.\n        parsed_tasks = parse_mom_document(contents)') 
replace_in_file(r'backend/app/routes/tasks.py', \"@router.put('/{task_id}', response_model=TaskRead)\", \"# PUT is limited to status and completion date because that matches the current UI editing workflow.\n@router.put('/{task_id}', response_model=TaskRead)\") 
replace_in_file(r'backend/app/routes/users.py', '@router.post(\"/\", response_model=UserRead, status_code=201)', '# Email uniqueness is enforced here so duplicate task owners do not enter the system accidentally.\n@router.post(\"/\", response_model=UserRead, status_code=201)') 
replace_in_file(r'backend/app/services/mom_parser.py', 'EXPECTED_HEADERS = [', '# These headers mirror the approved company MOM template, so parser matching stays predictable.\nEXPECTED_HEADERS = [') 
replace_in_file(r'backend/app/services/mom_parser.py', '        if normalized_headers[: len(expected_headers)] != expected_headers:', '        # Only the approved agenda table should be parsed; unrelated tables are skipped.\n        if normalized_headers[: len(expected_headers)] != expected_headers:') 
replace_in_file(r'backend/app/services/mom_parser.py', '            if not any(cells):', '            # Empty rows are ignored so blank spacing in Word does not create fake tasks.\n            if not any(cells):')
 
replace_in_file(r'frontend/services/api.ts', 'const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? \"http://127.0.0.1:8000\";', '// The frontend defaults to localhost so developers can run the full stack without extra setup.\nconst API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? \"http://127.0.0.1:8000\";') 
