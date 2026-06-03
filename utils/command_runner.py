import subprocess

ALLOWED_COMMANDS = {
    "uptime": ["uptime"],
    "disk":   ["df", "-h"],
    "memory": ["free", "-m"],
    "user":   ["whoami"],
}

def run_command(command_key: str) -> dict:
    if command_key not in ALLOWED_COMMANDS:
        return {"success": False, "command": command_key, "output": None, "error": f"'{command_key}' is not allowed."}
    cmd = ALLOWED_COMMANDS[command_key]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if result.returncode != 0:
            return {"success": False, "command": " ".join(cmd), "output": None, "error": result.stderr.strip()}
        return {"success": True, "command": " ".join(cmd), "output": result.stdout.strip(), "error": None}
    except FileNotFoundError:
        return {"success": False, "command": " ".join(cmd), "output": None, "error": f"Command not found: '{cmd[0]}'"}
    except subprocess.TimeoutExpired:
        return {"success": False, "command": " ".join(cmd), "output": None, "error": "Command timed out."}
    except Exception as exc:
        return {"success": False, "command": " ".join(cmd), "output": None, "error": f"Error: {str(exc)}"}
