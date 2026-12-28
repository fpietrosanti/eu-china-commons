#!/bin/bash
# Steady contact enrichment (ticket #7): every day at 08:00 Rome, 160 hosts (about 50 min), then refill the queue and refresh the dashboard.
cd /home/euchina/eu-china-commons || exit 1
PY=/home/ubuntu/progetti/consorzio-asi-ped/.venv/bin/python
while true; do
  h=$(TZ=Europe/Rome date +%H)
  if [ "$h" = "08" ] && [ "$(cat /home/ubuntu/.eucc-enrich-last 2>/dev/null)" != "$(date +%F)" ]; then
    date +%F > /home/ubuntu/.eucc-enrich-last
    $PY tools/mail/enrich.py 160 >> /home/ubuntu/eucc-enrich.log 2>&1
    $PY tools/mail/build_queue.py >> /home/ubuntu/eucc-enrich.log 2>&1
    $PY tools/mail/build_dashboard.py --refresh >> /home/ubuntu/eucc-enrich.log 2>&1
  fi
  sleep 600
done
