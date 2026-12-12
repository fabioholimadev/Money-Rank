"""Planilha do professor (porte de GET /api/export.xlsx da API Node)."""
import hashlib
import io
import json
import re
from datetime import datetime

from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from .periods import public_class

CLASS_FILTERS = {'TODAS', '3DSA', '3DSB'}
# Respostas, gabarito e pesos não saem da plataforma.
HIDDEN_KEY = re.compile(r'answer|correct|weight|delta', re.IGNORECASE)
HEADER_FONT = Font(bold=True, color='FFFFFFFF')
HEADER_FILL = PatternFill(fill_type='solid', fgColor='FF0F172A')
COLUMN_WIDTH = 12


def pseudonymize(uid):
    return hashlib.sha256(str(uid).encode('utf-8')).hexdigest()[:16]


def js_stringify(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def normalize_row(row):
    normalized = dict(row)
    if normalized.get('studentUid'):
        normalized['studentId'] = pseudonymize(normalized['studentUid'])
        del normalized['studentUid']
    if normalized.get('classGroup') and not normalized.get('classId'):
        normalized['classId'] = public_class(normalized['classGroup'])
    normalized.pop('classGroup', None)
    if isinstance(normalized.get('details'), (dict, list)):
        normalized['details'] = js_stringify(normalized['details'])
    return {key: value for key, value in normalized.items() if not HIDDEN_KEY.search(key)}


def filter_rows(rows, class_id):
    normalized = [normalize_row(row) for row in rows or []]
    return [
        row for row in normalized
        if class_id == 'TODAS' or not row.get('classId') or row.get('classId') == class_id
    ]


def with_research_consent(rows, consented_uids):
    """Marca em cada aluno se o responsável autorizou o uso na pesquisa (termo LGPD)."""
    if consented_uids is None:
        return rows
    return [
        {**row, 'researchConsent': 'sim' if row.get('studentUid') in consented_uids else 'não'}
        for row in rows or []
    ]


def build_sheets(period_id, class_id, dashboard, export_rows, consented_uids=None):
    students = with_research_consent(dashboard.get('studentMetrics'), consented_uids)
    return [
        ('Resumo', [{'periodId': period_id, 'classFilter': class_id, **(dashboard.get('summary') or {})}]),
        ('Alunos', filter_rows(students, class_id)),
        ('Tentativas', filter_rows(export_rows.get('attempts'), class_id)),
        ('Atividades', filter_rows(dashboard.get('phaseMetrics'), class_id)),
        ('Transações', filter_rows(export_rows.get('transactions'), class_id)),
        ('Auditoria', filter_rows(export_rows.get('audit'), class_id)),
    ]


def _cell(value):
    if isinstance(value, str):
        return ILLEGAL_CHARACTERS_RE.sub('', value)
    if isinstance(value, (dict, list)):
        return js_stringify(value)
    return value


def build_workbook(sheets):
    workbook = Workbook()
    workbook.remove(workbook.active)
    workbook.properties.creator = 'Money Rank'
    workbook.properties.created = datetime.now()
    for name, rows in sheets:
        sheet = workbook.create_sheet(name)
        keys = list(dict.fromkeys(key for row in rows for key in row))
        sheet.append(keys or ['sem_dados'])
        for row in rows:
            sheet.append([_cell(row.get(key)) for key in keys])
        for cell in sheet[1]:
            cell.font = HEADER_FONT
            cell.fill = HEADER_FILL
        sheet.freeze_panes = 'A2'
        last_column = get_column_letter(max(len(keys), 1))
        sheet.auto_filter.ref = f'A1:{last_column}{max(sheet.max_row, 1)}'
        for index in range(1, max(len(keys), 1) + 1):
            sheet.column_dimensions[get_column_letter(index)].width = COLUMN_WIDTH
    buffer = io.BytesIO()
    workbook.save(buffer)
    return buffer.getvalue()
