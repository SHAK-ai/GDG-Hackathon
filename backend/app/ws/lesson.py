from uuid import UUID
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
router = APIRouter()
@router.websocket("/ws/lesson/{session_id}")
async def lesson_socket(websocket: WebSocket, session_id: UUID):
    await websocket.accept()
    await websocket.send_json({"type": "lesson_state", "session_id": str(session_id), "status": "teaching"})
    try:
        while True:
            event = await websocket.receive_json()
            if event.get("type") == "interrupt": await websocket.send_json({"type": "lesson_state", "status": "answering"})
            elif event.get("type") == "control" and event.get("action") == "end":
                await websocket.send_json({"type": "lesson_state", "status": "ended"}); break
            else: await websocket.send_json({"type": "ack", "event": event.get("type")})
    except WebSocketDisconnect: return
