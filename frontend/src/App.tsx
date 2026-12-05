import { useState } from "react";
const API = import.meta.env.VITE_API_URL ?? "http://localhost:8000";
export default function App() {
  const [topic, setTopic] = useState("Newton's Second Law"); const [status, setStatus] = useState("ready"); const [sessionId, setSessionId] = useState<string>(); const [conversationUrl, setConversationUrl] = useState<string>();
  async function start() { setStatus("starting"); const response = await fetch(`${API}/api/sessions`, {method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({topic,difficulty:"beginner"})}); const session = await response.json(); setSessionId(session.id); setConversationUrl(session.tavus_conversation_url); setStatus("teaching"); }
  return <main><h1>EduAvatar</h1><p>Agentic 3D AI Teacher</p><label>Topic <input value={topic} onChange={event=>setTopic(event.target.value)} /></label><button onClick={start} disabled={status==="starting"}>{status==="starting"?"Starting...":"Start lesson"}</button><section aria-live="polite"><p>Status: {status}</p>{sessionId&&<p>Session: {sessionId}</p>}{conversationUrl&&<a href={conversationUrl} target="_blank" rel="noreferrer">Open Tavus classroom</a>}</section></main>;
}
