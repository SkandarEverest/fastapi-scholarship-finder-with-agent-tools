from typing import AsyncGenerator, cast

from agents import RawResponsesStreamEvent, Runner, Session
from agents.extensions.memory import SQLAlchemySession
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from openai.types.responses import ResponseTextDeltaEvent

from app.agent import agent
from app.schemas import ChatRequest


router = APIRouter()


async def stream_agent_response(message: str, session_id: str) -> AsyncGenerator[str, None]:
    sqlite_session = SQLAlchemySession.from_url(
        session_id,
        url="sqlite+aiosqlite:///./dev.db",
        create_tables=True,
    )
    session = cast(Session, sqlite_session)

    runner = Runner.run_streamed(
        agent,
        input=message,
        session=session,
        max_turns=20,
    )

    async for event in runner.stream_events():
        if event.type == "raw_response_event" and isinstance(event, RawResponsesStreamEvent):
            if isinstance(event.data, ResponseTextDeltaEvent):
                yield event.data.delta


@router.post("/stream")
async def chat_stream(payload: ChatRequest):
    async def event_stream():
        async for chunk in stream_agent_response(payload.message, payload.session_id):
            yield chunk

    return StreamingResponse(event_stream(), media_type="text/plain")