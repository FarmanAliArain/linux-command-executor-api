# Linux Command Executor API

## Project Overview
This project is a FastAPI-based REST API that executes predefined Linux commands and returns their output in JSON format.

## Features
- Health Check Endpoint
- System Uptime API
- Disk Usage API
- Memory Usage API
- Current User API
- Error Handling
- Secure command execution using subprocess

## API Endpoints

### GET /health
Returns:
```json
{"status":"healthy"}
