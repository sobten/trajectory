#!/bin/sh
# Ежедневный бэкап PostgreSQL с ротацией (FR-7.5).
# Хранит последние BACKUP_KEEP копий (по умолчанию 30).
set -eu

BACKUP_DIR="${BACKUP_DIR:-/backups}"
KEEP="${BACKUP_KEEP:-30}"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
FILE="${BACKUP_DIR}/study_portal_${STAMP}.dump"

mkdir -p "${BACKUP_DIR}"
pg_dump --format=custom --file="${FILE}"
echo "[backup] создан ${FILE}"

# Ротация: удаляем всё сверх последних KEEP копий
ls -1t "${BACKUP_DIR}"/study_portal_*.dump 2>/dev/null | tail -n +"$((KEEP + 1))" | while read -r old; do
  rm -f "${old}"
  echo "[backup] удалён устаревший ${old}"
done
