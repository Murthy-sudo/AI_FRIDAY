import random, datetime

def generate_incident_batch(n=20):
    templates = [
        {"service":"API Gateway","issue":"High latency","resolution":"Scale up nodes","severity":"High"},
        {"service":"Database","issue":"Connection timeout","resolution":"Restart DB cluster","severity":"Critical"},
        {"service":"Cache","issue":"Memory leak","resolution":"Flush cache & patch","severity":"Medium"},
        {"service":"Auth Service","issue":"Token expiry mismatch","resolution":"Sync clock & refresh tokens","severity":"Low"},
        {"service":"Load Balancer","issue":"Uneven traffic distribution","resolution":"Rebalance nodes","severity":"Medium"}
    ]
    incidents = []
    for i in range(n):
        t = random.choice(templates)
        incidents.append({
            "incident_id": random.randint(1000,9999),
            "timestamp": datetime.datetime.now().isoformat(),
            "service": t["service"],
            "issue": t["issue"],
            "resolution_hint": t["resolution"],
            "severity": t["severity"]
        })
    return incidents
