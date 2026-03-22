# The MOM parser converts the company Word template into structured task records for persistence.
from io import BytesIO 
 
from docx import Document 
 
 
EXPECTED_HEADERS = [ 
    'No', 
    'Point Discussed and Decision Taken', 
    'Action By Whom', 
    'Date', 
    'Follow up By', 
    'Completed On', 
] 
 
 
def _normalize(text: str) -> str: 
    return ' '.join(text.split()).strip().lower() 
 
 
def _clean_cell(value: str) -> str | None: 
    cleaned = ' '.join(value.split()).strip() 
    return cleaned or None 
 
 
def _parse_agenda_no(value: str | None) -> int | str | None: 
    if value is None: 
        return None 
    return int(value) if value.isdigit() else value 
 
 
def parse_mom_document(file_bytes: bytes) -> list[dict[str, int | str | None]]: 
    document = Document(BytesIO(file_bytes)) 
 
    for table in document.tables: 
        if not table.rows: 
            continue 
 
        headers = [_clean_cell(cell.text) or '' for cell in table.rows[0].cells] 
        normalized_headers = [_normalize(header) for header in headers] 
        expected_headers = [_normalize(header) for header in EXPECTED_HEADERS] 
 
        if normalized_headers[: len(expected_headers)] != expected_headers: 
            continue 
 
        tasks: list[dict[str, int | str | None]] = [] 
        for row in table.rows[1:]: 
            cells = [_clean_cell(cell.text) for cell in row.cells] 
            if not any(cells): 
                continue 
 
            completed_on = cells[5] if len(cells) > 5 else None 
            tasks.append( 
                { 
                    'agenda_no': _parse_agenda_no(cells[0] if len(cells) > 0 else None), 
                    'task_description': cells[1] if len(cells) > 1 else None, 
                    'assigned_to': cells[2] if len(cells) > 2 else None, 
                    'deadline': cells[3] if len(cells) > 3 else None, 
                    'follow_up_by': cells[4] if len(cells) > 4 else None, 
                    'completed_on': completed_on, 
                    'status': 'Completed' if completed_on else 'Pending', 
                } 
            ) 
 
        return tasks 
 
    raise ValueError('No MOM agenda table matching the expected headers was found')
