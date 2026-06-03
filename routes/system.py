from fastapi import APIRouter
from utils.command_runner import run_command

router = APIRouter(prefix="/system", tags=["System Info"])

@router.get("/uptime")
def get_uptime():
    result = run_command("uptime")
    return {"endpoint": "GET /system/uptime", "success": result["success"], "command": result["command"], "output": result["output"], "error": result["error"]}

@router.get("/disk")
def get_disk_usage():
    result = run_command("disk")
    return {"endpoint": "GET /system/disk", "success": result["success"], "command": result["command"], "output": result["output"], "error": result["error"]}

@router.get("/memory")
def get_memory_usage():
    result = run_command("memory")
    return {"endpoint": "GET /system/memory", "success": result["success"], "command": result["command"], "output": result["output"], "error": result["error"]}

@router.get("/user")
def get_current_user():
    result = run_command("user")
    return {"endpoint": "GET /system/user", "success": result["success"], "command": result["command"], "output": result["output"], "error": result["error"]}
