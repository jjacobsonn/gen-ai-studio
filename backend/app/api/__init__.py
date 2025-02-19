"""
This file initializes the `api` package.
It allows importing routes easily from `app.api`.

Example usage:
    from app.api import router
"""
from .routes import router  # Exposes `router` for easy imports