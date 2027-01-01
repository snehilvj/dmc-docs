data = {
  "user": {
    "name": "John Doe",
    "address": {
      "street": "123 Main St",
      "city": "Springfield",
      "state": "IL",
      "zip": "62704",
      "coordinates": {
        "lat": 39.7817,
        "lng": -89.6501
      }
    },
    "contacts": [
      {
        "type": "email",
        "value": "john@example.com"
      },
      {
        "type": "phone",
        "value": "+1-555-0123"
      }
    ]
  }
}


error_data = {
    "timestamp": "2026-12-31T09:15:22",
    "level": "ERROR",
    "message": "Database connection failed",
    "service": "user-service",
    "exception": {
        "type": "ConnectionTimeout",
        "message": "Connection timed out after 30 seconds"
    },
    "request": {
        "method": "POST",
        "path": "/api/users",
        "request_id": "req-12345"
    }
}
