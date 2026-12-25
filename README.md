# Dropit
Send files and text between my iPhone and Windows laptop, over Tailscale.

## Features
- Send multiple photos/files to the laptop (duplicates are kept)
- Download files from the laptop
- Shared text box

## Run
    python -m venv venv
    venv\Scripts\pip install fastapi uvicorn
    venv\Scripts\python server.py
    tailscale serve --bg 8765

## Limitations
The laptop must be on, and both devices need Tailscale.