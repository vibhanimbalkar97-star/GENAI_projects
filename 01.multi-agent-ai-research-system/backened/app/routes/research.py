
import asyncio
import json

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.schemas.research import ResearchRequest
from app.workflows.research_pipeline import run_research_pipeline

router = APIRouter()


async def event_stream(topic: str):

    queue = asyncio.Queue()
    loop = asyncio.get_running_loop()

    def emit(event):
        loop.call_soon_threadsafe(
            queue.put_nowait,
            event
        )

    def worker():
        try:
            result = run_research_pipeline(topic, emit)

            emit({
                "type": "report",
                "report": result["report"],
                "feedback": result["feedback"]
            })

            emit({
                "type": "done"
            })

        except Exception as error:
            emit({
                "type": "error",
                "message": str(error)
            })

        finally:
            emit(None)

    task = asyncio.create_task(
        asyncio.to_thread(worker)
    )

    while True:
        event = await queue.get()

        if event is None:
            break

        yield f"data: {json.dumps(event)}\n\n"

    await task


@router.post("/stream")
async def research_stream(request: ResearchRequest):

    return StreamingResponse(
        event_stream(request.topic),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )
