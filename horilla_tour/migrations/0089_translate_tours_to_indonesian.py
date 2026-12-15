import json
from pathlib import Path

from django.db import migrations


def apply_indonesian(apps, schema_editor):
    """Overwrite seeded tour titles/descriptions with Indonesian text.

    Reads horilla_tour/id_tours.json (slug -> {title, description,
    steps: {sequence -> {title, description}}}). Runs after all seed
    migrations so fresh installs get Indonesian content automatically.
    """
    data_path = Path(__file__).resolve().parent.parent / "id_tours.json"
    if not data_path.exists():
        return
    data = json.loads(data_path.read_text(encoding="utf-8"))

    Tour = apps.get_model("horilla_tour", "Tour")
    TourStep = apps.get_model("horilla_tour", "TourStep")

    for slug, payload in data.items():
        try:
            tour = Tour.objects.get(slug=slug)
        except Tour.DoesNotExist:
            continue
        tour.title = payload["title"]
        if payload.get("description"):
            tour.description = payload["description"]
        tour.save(update_fields=["title", "description"])
        for seq, step_payload in payload.get("steps", {}).items():
            TourStep.objects.filter(tour=tour, sequence=int(seq)).update(
                title=step_payload["title"],
                description=step_payload.get("description") or "",
            )


class Migration(migrations.Migration):

    dependencies = [
        ("horilla_tour", "0088_alter_tour_is_active_alter_tourprogress_is_active_and_more"),
    ]

    operations = [
        migrations.RunPython(apply_indonesian, migrations.RunPython.noop),
    ]
