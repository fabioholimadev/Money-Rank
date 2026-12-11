"""SQL copiado sem alteração de dataconnect/connector (queries.gql e mutations.gql).

Estúdio editorial: rascunhos, revisão, publicação, pesquisas e arquivos. Os parâmetros $N viraram %(pN)s e o % literal virou %%,
como pede o psycopg. Gerado por script; não editar à mão.
"""

# UpdateLearningModuleDraftEditorial.updatedCount — params: [$versionId, $title, $changeSummary, $payload, $actorUid]
UPDATE_LEARNING_MODULE_DRAFT_EDITORIAL_UPDATED_COUNT = """
WITH updated AS (
  UPDATE learning_module_versions
  SET
    title = BTRIM(%(p2)s),
    change_summary = BTRIM(%(p3)s),
    payload = %(p4)s::jsonb,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    id = %(p1)s::uuid
    AND status = 'DRAFT'
  RETURNING id, module_key, version, status
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, details, created_at
)
SELECT
  gen_random_uuid(), 'LEARNING_MODULE', id, module_key, version,
  'UPDATED', %(p5)s, BTRIM(%(p3)s),
  jsonb_build_object('status', status::text), CURRENT_TIMESTAMP
FROM updated
    
"""

# UpdateActivityDefinitionDraftEditorial.updatedCount — params: [$versionId, $title, $changeSummary, $payload, $actorUid]
UPDATE_ACTIVITY_DEFINITION_DRAFT_EDITORIAL_UPDATED_COUNT = """
WITH updated AS (
  UPDATE activity_definition_versions
  SET
    title = BTRIM(%(p2)s),
    change_summary = BTRIM(%(p3)s),
    payload = %(p4)s::jsonb,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    id = %(p1)s::uuid
    AND status = 'DRAFT'
  RETURNING id, activity_key, version, status
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, details, created_at
)
SELECT
  gen_random_uuid(), 'ACTIVITY_DEFINITION', id, activity_key, version,
  'UPDATED', %(p5)s, BTRIM(%(p3)s),
  jsonb_build_object('status', status::text), CURRENT_TIMESTAMP
FROM updated
    
"""

# SubmitLearningModuleForReviewEditorial.submittedCount — params: [$versionId, $actorUid]
SUBMIT_LEARNING_MODULE_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT = """
WITH updated AS (
  UPDATE learning_module_versions
  SET status = 'IN_REVIEW', updated_at = CURRENT_TIMESTAMP
  WHERE id = %(p1)s::uuid AND status = 'DRAFT'
  RETURNING id, module_key, version
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, created_at
)
SELECT gen_random_uuid(), 'LEARNING_MODULE', id, module_key, version,
  'SUBMITTED', %(p2)s, 'Enviado para revisão', CURRENT_TIMESTAMP
FROM updated
    
"""

# SubmitActivityDefinitionForReviewEditorial.submittedCount — params: [$versionId, $actorUid]
SUBMIT_ACTIVITY_DEFINITION_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT = """
WITH updated AS (
  UPDATE activity_definition_versions
  SET status = 'IN_REVIEW', updated_at = CURRENT_TIMESTAMP
  WHERE id = %(p1)s::uuid AND status = 'DRAFT'
  RETURNING id, activity_key, version
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, created_at
)
SELECT gen_random_uuid(), 'ACTIVITY_DEFINITION', id, activity_key,
  version, 'SUBMITTED', %(p2)s, 'Enviado para revisão', CURRENT_TIMESTAMP
FROM updated
    
"""

# PublishLearningModuleVersionEditorial.publishedCount — params: [$versionId, $actorUid]
PUBLISH_LEARNING_MODULE_VERSION_EDITORIAL_PUBLISHED_COUNT = """
WITH teacher AS (
  SELECT firebase_uid
  FROM users
  WHERE firebase_uid = %(p2)s AND role = 'TEACHER' AND profile_completed
),
target AS (
  SELECT candidate.id, candidate.module_key, candidate.version
  FROM learning_module_versions AS candidate
  WHERE
    candidate.id = %(p1)s::uuid
    AND candidate.status = 'IN_REVIEW'
    AND EXISTS (SELECT 1 FROM teacher)
  FOR UPDATE
),
archived AS (
  UPDATE learning_module_versions AS existing
  SET
    status = 'ARCHIVED', publication_key = NULL,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    existing.module_key = (SELECT module_key FROM target)
    AND existing.status = 'PUBLISHED'
  RETURNING existing.id
),
published AS (
  UPDATE learning_module_versions AS selected
  SET
    status = 'PUBLISHED',
    publication_key = selected.module_key,
    published_by_uid = %(p2)s,
    published_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    selected.id = (SELECT id FROM target)
    AND selected.status = 'IN_REVIEW'
    AND (SELECT COUNT(*) FROM archived) >= 0
  RETURNING selected.id, selected.module_key, selected.version,
    selected.status, selected.published_at
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, details, created_at
)
SELECT gen_random_uuid(), 'LEARNING_MODULE', id, module_key, version,
  'PUBLISHED', %(p2)s, 'Versão publicada',
  jsonb_build_object('archivedVersions', (SELECT COUNT(*) FROM archived)),
  CURRENT_TIMESTAMP
FROM published
    
"""

# PublishActivityDefinitionVersionEditorial.publishedCount — params: [$versionId, $actorUid]
PUBLISH_ACTIVITY_DEFINITION_VERSION_EDITORIAL_PUBLISHED_COUNT = """
WITH teacher AS (
  SELECT firebase_uid
  FROM users
  WHERE firebase_uid = %(p2)s AND role = 'TEACHER' AND profile_completed
),
target AS (
  SELECT candidate.id, candidate.activity_key, candidate.version
  FROM activity_definition_versions AS candidate
  WHERE
    candidate.id = %(p1)s::uuid
    AND candidate.status = 'IN_REVIEW'
    AND EXISTS (SELECT 1 FROM teacher)
    AND NOT EXISTS (
      SELECT 1
      FROM jsonb_array_elements(
        (CASE
          WHEN jsonb_typeof(candidate.payload->'knowledge') = 'array'
            THEN candidate.payload->'knowledge'
          ELSE '[]'::jsonb
        END) ||
        (CASE
          WHEN jsonb_typeof(candidate.payload->'cards') = 'array'
            THEN candidate.payload->'cards'
          ELSE '[]'::jsonb
        END)
      ) AS reviewed(item)
      WHERE
        reviewed.item ? 'review'
        AND (
          reviewed.item->'review'->>'pedagogical'
            IS DISTINCT FROM 'teacher_approved'
          OR reviewed.item->'review'->>'technical'
            NOT IN ('source_verified', 'project_created')
          OR (
            reviewed.item->'review'->>'technical' = 'source_verified'
            AND NOT EXISTS (
              SELECT 1
              FROM research_reviews AS approval
              WHERE
                approval.activity_key = candidate.activity_key
                AND approval.fact_key = reviewed.item->>'id'
                AND approval.status = 'TEACHER_APPROVED'
                AND approval.reviewed_by_uid IS NOT NULL
                AND approval.reviewed_at IS NOT NULL
                AND approval.source_url = COALESCE(
                  reviewed.item->'source'->>'url',
                  reviewed.item->'evidence'->>'url'
                )
                AND (
                  reviewed.item->>'claim' IS NULL
                  OR approval.claim = reviewed.item->>'claim'
                )
            )
          )
        )
    )
  FOR UPDATE
),
archived AS (
  UPDATE activity_definition_versions AS existing
  SET
    status = 'ARCHIVED', publication_key = NULL,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    existing.activity_key = (SELECT activity_key FROM target)
    AND existing.status = 'PUBLISHED'
  RETURNING existing.id
),
published AS (
  UPDATE activity_definition_versions AS selected
  SET
    status = 'PUBLISHED',
    publication_key = selected.activity_key,
    published_by_uid = %(p2)s,
    published_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    selected.id = (SELECT id FROM target)
    AND selected.status = 'IN_REVIEW'
    AND (SELECT COUNT(*) FROM archived) >= 0
  RETURNING selected.id, selected.activity_key, selected.version,
    selected.status, selected.published_at
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, details, created_at
)
SELECT gen_random_uuid(), 'ACTIVITY_DEFINITION', id, activity_key,
  version, 'PUBLISHED', %(p2)s, 'Versão publicada',
  jsonb_build_object('archivedVersions', (SELECT COUNT(*) FROM archived)),
  CURRENT_TIMESTAMP
FROM published
    
"""

# ReviewResearchEditorial.reviewedCount — params: [$reviewId, $status, $reviewNotes, $actorUid]
REVIEW_RESEARCH_EDITORIAL_REVIEWED_COUNT = """
WITH teacher AS (
  SELECT firebase_uid FROM users
  WHERE firebase_uid = %(p4)s AND role = 'TEACHER' AND profile_completed
),
reviewed AS (
  UPDATE research_reviews
  SET
    status = %(p2)s::research_review_status,
    review_notes = NULLIF(BTRIM(%(p3)s), ''),
    reviewed_by_uid = %(p4)s,
    reviewed_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    id = %(p1)s::uuid
    AND status = 'PENDING_TEACHER_REVIEW'
    AND %(p2)s::research_review_status IN ('TEACHER_APPROVED', 'REJECTED')
    AND EXISTS (SELECT 1 FROM teacher)
  RETURNING id, fact_key, status
)
INSERT INTO editorial_audit_log (
  id, entity_type, entity_id, entity_key, version, action,
  actor_uid, summary, created_at
)
SELECT gen_random_uuid(), 'RESEARCH_REVIEW', id, fact_key, 1,
  CASE WHEN status = 'TEACHER_APPROVED' THEN 'APPROVED' ELSE 'REJECTED' END,
  %(p4)s, COALESCE(NULLIF(BTRIM(%(p3)s), ''), 'Revisão pedagógica'),
  CURRENT_TIMESTAMP
FROM reviewed
    
"""

# CreateContentAssetEditorial.createdAsset — params: [$assetId $entityType $entityId $assetType $displayName $url $storagePath $mimeType $sizeBytes $sha256 $actorUid]
CREATE_CONTENT_ASSET_EDITORIAL_CREATED_ASSET = """
INSERT INTO content_assets (
  id, entity_type, entity_id, asset_type, display_name, url,
  storage_path, mime_type, size_bytes, sha256, created_by_uid, created_at
)
SELECT
  %(p1)s::uuid, %(p2)s::editorial_entity_type, %(p3)s::uuid,
  %(p4)s::content_asset_type, BTRIM(%(p5)s), %(p6)s, %(p7)s, %(p8)s, %(p9)s::bigint,
  LOWER(%(p10)s), %(p11)s, CURRENT_TIMESTAMP
FROM users AS teacher
WHERE
  teacher.firebase_uid = %(p11)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
  AND (
    (
      %(p2)s::editorial_entity_type = 'LEARNING_MODULE'
      AND EXISTS (
        SELECT 1 FROM learning_module_versions AS version
        WHERE version.id = %(p3)s::uuid AND version.status = 'DRAFT'
      )
    )
    OR (
      %(p2)s::editorial_entity_type = 'ACTIVITY_DEFINITION'
      AND EXISTS (
        SELECT 1 FROM activity_definition_versions AS version
        WHERE version.id = %(p3)s::uuid AND version.status = 'DRAFT'
      )
    )
  )
RETURNING
  id, entity_type AS "entityType", entity_id AS "entityId",
  asset_type AS "assetType", display_name AS "displayName", url,
  storage_path AS "storagePath", mime_type AS "mimeType",
  size_bytes AS "sizeBytes", sha256, created_at AS "createdAt"
    
"""

# Nome da variável de cada $N, na ordem ($1, $2, ...). auth.uid é o usuário autenticado.
PARAMS = {
    'UPDATE_LEARNING_MODULE_DRAFT_EDITORIAL_UPDATED_COUNT': ['versionId', 'title', 'changeSummary', 'payload', 'actorUid'],
    'UPDATE_ACTIVITY_DEFINITION_DRAFT_EDITORIAL_UPDATED_COUNT': ['versionId', 'title', 'changeSummary', 'payload', 'actorUid'],
    'SUBMIT_LEARNING_MODULE_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT': ['versionId', 'actorUid'],
    'SUBMIT_ACTIVITY_DEFINITION_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT': ['versionId', 'actorUid'],
    'PUBLISH_LEARNING_MODULE_VERSION_EDITORIAL_PUBLISHED_COUNT': ['versionId', 'actorUid'],
    'PUBLISH_ACTIVITY_DEFINITION_VERSION_EDITORIAL_PUBLISHED_COUNT': ['versionId', 'actorUid'],
    'REVIEW_RESEARCH_EDITORIAL_REVIEWED_COUNT': ['reviewId', 'status', 'reviewNotes', 'actorUid'],
    'CREATE_CONTENT_ASSET_EDITORIAL_CREATED_ASSET': ['assetId', 'entityType', 'entityId', 'assetType', 'displayName', 'url', 'storagePath', 'mimeType', 'sizeBytes', 'sha256', 'actorUid'],
}
