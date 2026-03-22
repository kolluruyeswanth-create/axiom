# Parser tests protect the expected MOM table mapping and failure behavior.
import unittest 
from io import BytesIO 
 
from docx import Document 
 
from backend.app.services.mom_parser import parse_mom_document 
 
 
HEADERS = [ 
    'No', 
    'Point Discussed and Decision Taken', 
    'Action By Whom', 
    'Date', 
    'Follow up By', 
    'Completed On', 
] 
 
 
def build_document(rows: list[list[str]]) -> bytes: 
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
 
 
class MomParserTests(unittest.TestCase): 
    def test_parser_maps_rows_and_statuses(self) -> None: 
        file_bytes = build_document([ 
            [' 1 ', '  Test BLDC controller  ', ' Rahul ', ' 2026-03-20 ', ' Manager ', '   '], 
            ['2', 'Validate inverter casing', 'Priya', '2026-03-22', 'Lead', '2026-03-21'], 
            ['', '   ', '', '', '', ''], 
        ]) 
 
        tasks = parse_mom_document(file_bytes) 
 
        self.assertEqual(tasks, [ 
            { 
                'agenda_no': 1, 
                'task_description': 'Test BLDC controller', 
                'assigned_to': 'Rahul', 
                'deadline': '2026-03-20', 
                'follow_up_by': 'Manager', 
                'completed_on': None, 
                'status': 'Pending', 
            }, 
            { 
                'agenda_no': 2, 
                'task_description': 'Validate inverter casing', 
                'assigned_to': 'Priya', 
                'deadline': '2026-03-22', 
                'follow_up_by': 'Lead', 
                'completed_on': '2026-03-21', 
                'status': 'Completed', 
            }, 
        ]) 
 
    def test_parser_raises_when_agenda_table_missing(self) -> None: 
        document = Document() 
        table = document.add_table(rows=1, cols=2) 
        table.rows[0].cells[0].text = 'Wrong' 
        table.rows[0].cells[1].text = 'Headers' 
        buffer = BytesIO() 
        document.save(buffer) 
 
        with self.assertRaises(ValueError): 
            parse_mom_document(buffer.getvalue()) 
 
 
if __name__ == '__main__': 
    unittest.main()
