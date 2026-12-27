"""hardway — a tiny test framework built from the Python standard library only.

Reference solution for the course "Test Automation the (Very) Hard Way" (docs/very-hard-way/).
Spoiler: learners build this package themselves in vhw-workspace/.
"""
import os

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")
DRIVER_URL = os.environ.get("DRIVER_URL", "http://localhost:9515")
