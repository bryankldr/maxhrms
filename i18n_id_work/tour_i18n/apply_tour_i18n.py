#!/usr/bin/env python3
"""Apply translated tour JSON chunks back to the database."""
import json
import sys
from pathlib import Path

sys.path.insert(0, "/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0")
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")

import django
django.setup()

from horilla_tour.models import Tour, TourStep

BASE = Path("/home/bryankldr/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0/i18n_id_work/tour_i18n")

tours_updated = 0
steps_updated = 0
missing = []

for i in range(1, 6):
    f = BASE / f"tours_chunk{i}_id.json"
    if not f.exists():
        print(f"MISSING {f.name} — skipping")
        continue
    data = json.loads(f.read_text(encoding="utf-8"))
    for t in data:
        try:
            tour = Tour.objects.get(id=t["id"])
        except Tour.DoesNotExist:
            missing.append(("tour", t["id"]))
            continue
        tour.title = t["title"]
        if t.get("description") is not None:
            tour.description = t["description"]
        tour.save(update_fields=["title", "description"])
        tours_updated += 1
        for s in t.get("steps", []):
            try:
                step = TourStep.objects.get(id=s["id"])
            except TourStep.DoesNotExist:
                missing.append(("step", s["id"]))
                continue
            step.title = s["title"]
            step.description = s.get("description") or ""
            step.save(update_fields=["title", "description"])
            steps_updated += 1

print(f"tours updated: {tours_updated}, steps updated: {steps_updated}, missing: {len(missing)}")
if missing:
    print("missing ids:", missing[:20])
