"""Local eSIM eligibility enrichment with fictional, non-identifying inputs."""

CATALOG = {"orbit-a": True, "orbit-b": False}
PLANS = {"travel": True, "legacy": False}


def enrich(device_family, plan_class):
    if device_family not in CATALOG or plan_class not in PLANS:
        return {"readiness": "unknown", "next_step": "contact_support"}
    if not CATALOG[device_family] or not PLANS[plan_class]:
        return {"readiness": "ineligible", "next_step": "view_options"}
    return {"readiness": "ready", "next_step": "start_activation"}
