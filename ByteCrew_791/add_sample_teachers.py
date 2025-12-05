#!/usr/bin/env python3
import requests

API_BASE = "https://8081-kode-ws-793d2b9de.hebbale.academy"

teachers = [
    {"teacher_id": "T001", "name": "Dr. Sarah Johnson", "subject_handled": "maths"},
    {"teacher_id": "T002", "name": "Prof. Michael Chen", "subject_handled": "science"},
    {"teacher_id": "T003", "name": "Ms. Emily Davis", "subject_handled": "social"},
    {"teacher_id": "T004", "name": "Mr. Raj Sharma", "subject_handled": "sanskrit"}
]

for teacher in teachers:
    try:
        response = requests.post(f"{API_BASE}/teachers/", json=teacher)
        print(f"Added {teacher['name']}: {response.status_code}")
    except Exception as e:
        print(f"Error adding {teacher['name']}: {e}")