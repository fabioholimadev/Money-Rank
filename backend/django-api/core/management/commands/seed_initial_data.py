"""Carrega os dados iniciais num banco novo: economia e banco pedagógico (140 itens).

    python manage.py seed_initial_data

Pode ser repetido: atualiza o que já existe, sem duplicar. Não toca em alunos,
períodos, pontos nem conteúdo editorial (o Estúdio cria o seu na primeira
chamada). core/seed_data/pedagogical-bank.json é cópia de
functions/src/generated/pedagogical-bank.json.
"""
import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from core.models import EconomyConfig, PedagogicalBankLoad, PedagogicalItem

BANK = Path(__file__).resolve().parents[2] / 'seed_data' / 'pedagogical-bank.json'
# Mesmos valores de backend/render-api/scripts/provision-pilot.mjs.
ECONOMY = {
    'first_content_reward': 20,
    'first_activity_reward': 100,
    'repeat_activity_reward': 20,
    'rewarded_repeat_limit_per_day': None,
    'minimum_rewarded_attempt_interval_seconds': 30,
    'streak_tier_3_percent': 110,
    'streak_tier_5_percent': 120,
    'streak_tier_7_percent': 130,
}


class Command(BaseCommand):
    help = 'Carrega a configuração da economia e o banco pedagógico.'

    @transaction.atomic
    def handle(self, *args, **options):
        bank = json.loads(BANK.read_text(encoding='utf-8'))
        now = timezone.now()
        EconomyConfig.objects.update_or_create(config_key='default', defaults={**ECONOMY, 'updated_at': now})
        existing = set(PedagogicalItem.objects.values_list('activity_id', 'version', 'item_id'))
        items = bank['items']
        updated = sum(1 for item in items if (item['activityId'], item['version'], item['itemId']) in existing)
        load, _ = PedagogicalBankLoad.objects.update_or_create(
            load_hash=bank['sourceHash'],
            defaults={
                'load_version': bank['loadVersion'],
                'source_file': Path(bank['sourceFile']).name,
                'item_count': len(items),
                'inserted_count': len(items) - updated,
                'updated_count': updated,
                'imported_at': now,
            },
        )
        for item in items:
            values = {
                'phase_number': item['phaseNumber'],
                'item_type': item['itemType'],
                'character_id': item['characterId'] or None,
                'difficulty': item['difficulty'],
                'stage': item['stage'],
                'path_condition': item['pathCondition'] or None,
                'public_payload': item['publicPayload'],
                'secret_payload': item['secretPayload'],
                'source_id': item['sourceId'],
                'source_url': item['sourceUrl'],
                'tags': item['tags'],
                'active': item['active'],
                'review_status': item['reviewStatus'],
                'origin': item['origin'],
                'content_hash': item['contentHash'],
                'load': load,
                'updated_at': now,
            }
            key = {'activity_id': item['activityId'], 'version': item['version'], 'item_id': item['itemId']}
            # Chave composta: filter/update em vez de update_or_create.
            if not PedagogicalItem.objects.filter(**key).update(**values):
                PedagogicalItem.objects.create(**key, **values, created_at=now)
        self.stdout.write(self.style.SUCCESS(
            f'Economia configurada; banco pedagógico com {len(items)} itens ({len(items) - updated} novos).'
        ))
