# Mock AI agent for demo (replace with OpenAI/HuggingFace if available)

def summarize_incident(incident):
    return f"""
    Incident {incident['incident_id']} ({incident['service']}):
    Issue: {incident['issue']}
    Suggested Actions:
    1. {incident['resolution_hint']}
    2. Escalate to DevOps if unresolved.
    """
