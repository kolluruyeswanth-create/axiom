# API tests validate the backend contract end-to-end with an isolated test database and upload folder.
import os
import shutil
import unittest
from io import BytesIO
from pathlib import Path

from docx import Document
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

os.environ['DATABASE_URL'] = 'sqlite:///./test_bootstrap.db'

from backend.app.database import Base, get_db
from backend.app.main import app
from backend.app.routes import meetings as meeting_routes

HEADERS = [
    'No',
    'Point Discussed and Decision Taken',
    'Action By Whom',
    'Date',
    'Follow up By',
    'Completed On',
]


def build_mom_document(rows: list[list[str]]) -> bytes:
    document = Document()
    document.add_paragraph('Agenda')
    table = document.add_table(rows=1, cols=len(HEADERS))
    for index, header in enumerate(HEADERS):
        table.rows[0].cells[index].text = header
    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = value
    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.original_cwd = os.getcwd()
        self.db_path = os.path.join(self.original_cwd, 'backend', 'tests', 'test_api.db')
        self.upload_dir = Path(self.original_cwd) / 'backend' / 'tests' / 'test_uploads'
        self.original_upload_dir = meeting_routes.UPLOAD_DIR
        meeting_routes.UPLOAD_DIR = self.upload_dir
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        if self.upload_dir.exists():
            shutil.rmtree(self.upload_dir)
        self.engine = create_engine(f'sqlite:///{self.db_path}', connect_args={'check_same_thread': False})
        self.testing_session_local = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        Base.metadata.create_all(bind=self.engine)

        def override_get_db():
            db = self.testing_session_local()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)

    def tearDown(self) -> None:
        app.dependency_overrides.clear()
        meeting_routes.UPLOAD_DIR = self.original_upload_dir
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        if self.upload_dir.exists():
            shutil.rmtree(self.upload_dir)

    def test_backend_starts_without_errors(self) -> None:
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'message': 'Axiom MOM Task Tracker API is running'})

    def test_upload_mom_creates_meeting_and_tasks(self) -> None:
        file_bytes = build_mom_document([
            ['1', 'Test BLDC controller', 'Rahul', '2026-03-20', 'Manager', ''],
            ['2', 'Validate inverter casing', 'Priya', '2026-03-22', 'Lead', '2026-03-21'],
        ])
        response = self.client.post(
            '/upload-mom',
            files={'file': ('meeting.docx', file_bytes, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')},
        )
        self.assertEqual(response.status_code, 201)
        payload = response.json()
        self.assertEqual(payload['tasks_created'], 2)
        self.assertGreater(payload['meeting_id'], 0)
        self.assertTrue(self.upload_dir.exists())
        self.assertEqual(len(list(self.upload_dir.glob('*.docx'))), 1)

        meetings_response = self.client.get('/meetings/')
        self.assertEqual(meetings_response.status_code, 200)
        self.assertEqual(len(meetings_response.json()), 1)

        tasks_response = self.client.get('/tasks/')
        self.assertEqual(tasks_response.status_code, 200)
        tasks = tasks_response.json()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(sorted(task['status'] for task in tasks), ['Completed', 'Pending'])

    def test_task_creation_api(self) -> None:
        meeting_response = self.client.post(
            '/meetings/',
            json={
                'title': 'Weekly MOM',
                'venue': 'Plant 1',
                'meeting_date': '2026-03-14',
                'reference_no': 'MOM-001',
                'mom_file_url': 'backend/uploads/weekly.docx',
                'tasks': [],
            },
        )
        self.assertEqual(meeting_response.status_code, 201)
        meeting_id = meeting_response.json()['id']

        task_response = self.client.post(
            '/tasks/',
            json={
                'meeting_id': meeting_id,
                'agenda_no': '3',
                'task_description': 'Inspect motor assembly',
                'assigned_to': 'Ravi',
                'deadline': '2026-03-25',
                'follow_up_by': 'Supervisor',
                'completed_on': None,
                'status': 'Pending',
            },
        )
        self.assertEqual(task_response.status_code, 201)
        payload = task_response.json()
        self.assertEqual(payload['task_description'], 'Inspect motor assembly')
        self.assertEqual(payload['status'], 'Pending')

    def test_invalid_mom_file_rejected(self) -> None:
        response = self.client.post('/upload-mom', files={'file': ('meeting.txt', b'not a docx', 'text/plain')})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()['detail'], 'Only .docx files are supported')

    def test_empty_mom_table_creates_zero_tasks(self) -> None:
        file_bytes = build_mom_document([])
        response = self.client.post(
            '/upload-mom',
            files={'file': ('empty.docx', file_bytes, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')},
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['tasks_created'], 0)
        self.assertTrue(self.upload_dir.exists())

        tasks_response = self.client.get('/tasks/')
        self.assertEqual(tasks_response.status_code, 200)
        self.assertEqual(tasks_response.json(), [])

    def test_parse_preview_response(self) -> None:
        file_bytes = build_mom_document([['1', 'Check inverter panel', 'Amit', '2026-03-30', 'Lead', '']])
        response = self.client.post(
            '/meetings/parse-preview',
            files={'file': ('preview.docx', file_bytes, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload['detected_headers'], HEADERS)
        self.assertEqual(len(payload['tasks']), 1)
        self.assertEqual(payload['tasks'][0]['status'], 'Pending')

    def test_list_endpoints_support_pagination(self) -> None:
        for index in range(3):
            response = self.client.post(
                '/meetings/',
                json={
                    'title': f'Meeting {index}',
                    'venue': 'Plant 1',
                    'meeting_date': '2026-03-14',
                    'reference_no': f'MOM-{index}',
                    'mom_file_url': None,
                    'tasks': [],
                },
            )
            self.assertEqual(response.status_code, 201)

        meetings_response = self.client.get('/meetings/?skip=1&limit=1')
        self.assertEqual(meetings_response.status_code, 200)
        self.assertEqual(len(meetings_response.json()), 1)


if __name__ == '__main__':
    unittest.main()
