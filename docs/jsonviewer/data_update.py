
data1 = {
    "timestamp": "2026-12-31T10:00:00",
    "system": "production",
    "status": "healthy",
    "services": [
        {
            "name": "API",
            "status": "healthy",
            "metrics": {
                "cpu": 32,
                "memory": 64,
                "requests_per_second": 1250,
            },
        },
        {
            "name": "Database",
            "status": "healthy",
            "metrics": {
                "cpu": 45,
                "memory": 72,
                "connections": 120,
            },
        },
    ],
    "alerts": [],
}

data2 = {
    "timestamp": "2026-12-31T10:05:00",
    "system": "production",
    "status": "degraded",
    "services": [
        {
            "name": "API",
            "status": "healthy",
            "metrics": {
                "cpu": 38,
                "memory": 66,
                "requests_per_second": 1480,
            },
        },
        {
            "name": "Database",
            "status": "warning",
            "metrics": {
                "cpu": 89,
                "memory": 91,
                "connections": 245,
            },
        },
    ],
    "alerts": [
        {
            "severity": "warning",
            "service": "Database",
            "message": "High CPU and memory usage",
        },
        {
            "severity": "info",
            "service": "API",
            "message": "Increased request volume",
        },
    ],
}
