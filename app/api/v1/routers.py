"""Routers"""

from fastapi import APIRouter

from app.api.v1.endpoints import task, workflow

v1 = APIRouter()
v1.include_router(workflow.router, tags=["Workflow"])
v1.include_router(task.router, tags=["Task"])
