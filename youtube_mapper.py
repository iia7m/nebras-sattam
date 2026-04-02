from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import httpx # required for async http requests

app = FastAPI(title="Nebras Sattam YouTube Mapper")

class ResourceRequest(BaseModel):
    topic_tag: str
    course_code: str
    chapter: str
    language: str

class YoutubeResource(BaseModel):
    video_id: str
    title: str
    channel: str
    start_timestamp: str
    score: float
    reason_ar: str

# In a real app, IDs would be resolved dynamically.
APPROVED_CHANNELS = {
    "هندسة بلا حدود": "UC123_hendesa",
    "المهندس المحترف": "UC456_mohandes",
    "Nasser PSAU": "UC789_nasser"
}

@app.post("/map-resources", response_model=Dict[str, List[YoutubeResource]])
async def map_resources(req: ResourceRequest):
    """
    Search YouTube Data API restricted to approved channel IDs.
    Scores relevance based on keyword overlap (mocked here for hackathon).
    """
    # Mocking external API call
    # async with httpx.AsyncClient() as client:
    #    res = await client.get(f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={req.topic_tag}&channelId={channel_id}&key={API_KEY}")
    
    # Mock return for the sake of the hackathon demo
    resources = [
        YoutubeResource(
            video_id="dQw4w9WgXcQ",
            title=f"شرح مبسط لموضوع {req.topic_tag}",
            channel="هندسة بلا حدود",
            start_timestamp="04:12",
            score=0.94,
            reason_ar="يتطابق بشكل ممتاز مع الكلمات المفتاحية للمنهج"
        ),
        YoutubeResource(
            video_id="abcdefghijk",
            title=f"تطبيقات عملية على {req.topic_tag}",
            channel="Nasser PSAU",
            start_timestamp="12:05",
            score=0.87,
            reason_ar="شرح من أحد دكاترة الجامعة لنفس الفصل"
        )
    ]
    
    return {"resources": resources}
