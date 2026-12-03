#!/bin/sh
# Daily copy of Phantom's data volume (database and uploads). Keep the copies private. Cron: 0 3 * * * /path/to/deploy/backup.sh
set -e
mkdir -p "${PHANTOM_BACKUPS:-$HOME/phantom-backups}"
docker run --rm -v deploy_phantom-data:/data -v "${PHANTOM_BACKUPS:-$HOME/phantom-backups}":/out alpine tar czf "/out/phantom-$(date +%F).tgz" -C /data .
find "${PHANTOM_BACKUPS:-$HOME/phantom-backups}" -name 'phantom-*.tgz' -mtime +30 -delete
