#!/bin/sh
# Запускает crond с ежедневным бэкапом в 03:00 UTC.
set -eu

echo "0 3 * * * /usr/local/bin/backup.sh >> /proc/1/fd/1 2>&1" > /etc/crontabs/root
echo "[backup] планировщик запущен: ежедневно в 03:00 UTC, хранение ${BACKUP_KEEP:-30} копий"
exec crond -f -l 2
