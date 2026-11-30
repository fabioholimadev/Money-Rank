"""Períodos do professor, modo de teste e diagnóstico (SQL do SQL Connect sem alteração)."""
import uuid

from django.db import transaction

from ..engine.js import EngineError
from . import teacher_sql as q
from .periods import expire_test_runs
from .sql import execute, execute_returning_first, run_named, select_first, select_rows

TEST_ACCESS_POLICY = 'TEACHER_OWNER_ONLY'


def _returning(operation, /, **values):
    return execute_returning_first(*run_named(q, operation, values))


def _execute(operation, /, **values):
    return execute(*run_named(q, operation, values))


# ── Períodos (porte de competitionPeriodRepository.js) ───────────────────

def create_period(actor_uid, data):
    created = _returning(
        'CREATE_TEACHER_COMPETITION_PERIOD_CREATED_PERIOD',
        periodId=str(uuid.uuid4()), name=data['name'], startsAt=data['startsAt'], endsAt=data['endsAt'],
        status=data['status'], actorUid=actor_uid,
    )
    if created is None:
        raise EngineError('O período não foi criado. Confirme as datas e evite janelas sobrepostas.')
    return created


def update_period(actor_uid, data):
    updated = _returning(
        'UPDATE_TEACHER_COMPETITION_PERIOD_UPDATED_PERIOD',
        periodId=data['periodId'], name=data['name'], startsAt=data['startsAt'], endsAt=data['endsAt'],
        actorUid=actor_uid,
    )
    if updated is None:
        raise EngineError('O período não foi alterado. Ele pode estar encerrado ou sobrepor outra janela.')
    return updated


def set_period_status(actor_uid, data):
    # As raízes da mutação rodam em ordem numa transação: a compensação de
    # encerramento só acontece se o período ficou CLOSED.
    with transaction.atomic():
        updated = _returning(
            'SET_TEACHER_COMPETITION_PERIOD_STATUS_UPDATED_PERIOD',
            periodId=data['periodId'], status=data['status'], actorUid=actor_uid,
        )
        _execute(
            'SET_TEACHER_COMPETITION_PERIOD_STATUS_COMPENSATED_USERS',
            periodId=data['periodId'], status=data['status'], actorUid=actor_uid,
        )
    if updated is None:
        raise EngineError(
            'A transição foi recusada. Confirme a janela, o estado atual e se já existe um período ativo.',
        )
    return updated


def delete_period(actor_uid, data):
    deleted = _returning('DELETE_TEACHER_COMPETITION_PERIOD_DELETED_PERIOD', periodId=data['periodId'], actorUid=actor_uid)
    if deleted is None:
        raise EngineError('O período não foi apagado. Somente rascunhos ou períodos encerrados podem ser excluídos.')
    return deleted


# ── Modo de teste ────────────────────────────────────────────────────────

def teacher_test_run(actor_uid):
    """getTeacherTestRun: expira as vencidas e devolve a execução mais recente."""
    expire_test_runs()
    return select_first(*run_named(q, 'GET_TEACHER_TEST_RUN_TEST_RUN', {'actorUid': actor_uid}))


def activate_test_run(actor_uid, duration_minutes):
    return _execute(
        'ACTIVATE_TEACHER_TEST_RUN_AFFECTED_ROWS',
        testRunId=str(uuid.uuid4()), durationMinutes=duration_minutes, actorUid=actor_uid,
    )


def end_test_run(actor_uid, test_run_id):
    return _execute('END_TEACHER_TEST_RUN_AFFECTED_ROWS', testRunId=test_run_id, actorUid=actor_uid)


def clean_test_run(actor_uid, test_run_id):
    return _execute('CLEAN_TEACHER_TEST_RUN_AFFECTED_ROWS', testRunId=test_run_id, actorUid=actor_uid)


# ── Diagnóstico ──────────────────────────────────────────────────────────

def bank_counts():
    rows = select_rows(*run_named(q, 'GET_PEDAGOGICAL_BANK_STATUS_COUNTS', {}))
    return {row['activityId']: int(row.get('activeItems') or 0) for row in rows}
