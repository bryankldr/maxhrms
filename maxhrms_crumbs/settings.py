from maxhrms.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "maxhrms_crumbs.context_processors.breadcrumbs",
)
