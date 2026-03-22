from pathlib import Path 
 
def update(path_str, old, new): 
    path = Path(path_str) 
    text = path.read_text(encoding='utf-8') 
    if old in text: 
        path.write_text(text.replace(old, new), encoding='utf-8') 
 
update('backend/app/main.py', '@asynccontextmanager', '# Tables are created on startup for fast setup in development and early testing.\n@asynccontextmanager') 
update('backend/app/main.py', 'app.add_middleware(', '# CORS stays open by default during internal rollout; production can tighten this with environment values.\napp.add_middleware(') 
update('backend/app/database.py', 'database_url = settings.database_url', '# SQLite needs a thread flag for local development, while PostgreSQL does not.\ndatabase_url = settings.database_url') 
update('backend/app/database.py', 'def get_db()', '# This dependency gives each request its own session and guarantees cleanup afterwards.\ndef get_db()') 
update('backend/app/models.py', 'class TimestampMixin:', '# Shared timestamps avoid repeating the same created_at definition across multiple tables.\nclass TimestampMixin:') 
update('backend/app/schemas.py', 'class TaskBase(BaseModel):', '# Base schemas are reused to keep create, read, and update payloads aligned.\nclass TaskBase(BaseModel):') 
update('backend/app/routes/meetings.py', \"UPLOAD_DIR = Path('backend/uploads')\", \"# Uploaded MOM files are stored so the original document can be referenced later if needed.\nUPLOAD_DIR = Path('backend/uploads')\") 
update('backend/app/routes/meetings.py', 'parsed_tasks = parse_mom_document(contents)', '# Parsing happens before any database write so invalid files fail cleanly.\n        parsed_tasks = parse_mom_document(contents)') 
update('backend/app/routes/tasks.py', \"@router.put('/{task_id}', response_model=TaskRead)\", \"# PUT is limited to status and completion date because that matches the current UI editing workflow.\n@router.put('/{task_id}', response_model=TaskRead)\") 
update('backend/app/services/mom_parser.py', 'EXPECTED_HEADERS = [', '# These headers mirror the approved company MOM template, so parser matching stays predictable.\nEXPECTED_HEADERS = [') 
update('backend/app/services/mom_parser.py', 'if normalized_headers[: len(expected_headers)] != expected_headers:', '# Only the approved agenda table should be parsed; unrelated tables are skipped.\n        if normalized_headers[: len(expected_headers)] != expected_headers:') 
update('backend/app/services/mom_parser.py', 'if not any(cells):', '# Empty rows are ignored so blank spacing in Word does not create fake tasks.\n            if not any(cells):') 
update('frontend/services/api.ts', 'const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? \"http://127.0.0.1:8000\";', '// The frontend defaults to localhost so developers can run the full stack without extra setup.\nconst API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? \"http://127.0.0.1:8000\";') 
update('frontend/components/upload-mom-form.tsx', 'try {', 'try {\n      // FormData is required here because FastAPI expects a multipart file upload.') 
