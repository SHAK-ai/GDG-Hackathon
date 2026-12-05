import { useEffect, useRef, useState } from "react";
export function useSocket(sessionId: string, onMessage: (message: any) => void) {
  const socket = useRef<WebSocket | null>(null); const [connected, setConnected] = useState(false);
  useEffect(() => { if (!sessionId) return; const base = import.meta.env.VITE_API_URL ?? "http://localhost:8000"; const url = base.replace(/^http/, "ws") + `/ws/lesson/${sessionId}`; socket.current = new WebSocket(url); socket.current.onopen = () => setConnected(true); socket.current.onclose = () => setConnected(false); socket.current.onmessage = event => onMessage(JSON.parse(event.data)); return () => socket.current?.close(); }, [sessionId, onMessage]);
  return { connected, send: (payload: unknown) => socket.current?.send(JSON.stringify(payload)) };
}
