from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Ayah Reminder API")

AYAH_DATA = {
    "working": {"ayah": "62:10 – Then disperse in the land and seek of Allah’s bounty…", "why": "A reminder to seek your provision with trust while you work."},
    "studying": {"ayah": "20:114 – My Lord, increase me in knowledge.", "why": "A du’a for clarity and understanding while you study."},
    "exam": {"ayah": "20:114 – My Lord, increase me in knowledge.", "why": "A du’a for focus and ease during your exam."},
    "travelling": {"ayah": "43:13 – Exalted is He who subjected this to us…", "why": "A reminder that safety in travel is with Allah."},
    "resting": {"ayah": "78:9 – And made your sleep [a means for] rest", "why": "A reminder that rest is a mercy from Allah."},
    "happy": {"ayah": "14:7 – If you are grateful, I will surely increase you", "why": "A reminder that gratitude brings increase."},
    "sad": {"ayah": "94:5 – So verily, with hardship comes ease", "why": "A reminder that ease follows hardship."},
    "depressed": {"ayah": "39:53 – Do not despair of the mercy of Allah", "why": "A reminder that Allah’s mercy is always available."},
    "difficulty": {"ayah": "2:286 – Allah does not burden a soul more than it can bear", "why": "A reminder that you’re given only what you can handle."},
    "loneliness": {"ayah": "50:16 – And We are closer to him than [his] jugular vein", "why": "A reminder that Allah is always near."},
    "sick": {"ayah": "26:80 – And when I am ill, it is He who cures me", "why": "A reminder that healing comes from Allah."},
}

class MomentRequest(BaseModel):
    moment: str

@app.post("/ayah")
def get_ayah(req: MomentRequest):
    key = req.moment.lower()
    result = AYAH_DATA.get(key)
    if not result:
        return {"error": "Moment not found. Try one of: " + ", ".join(AYAH_DATA.keys())}
    return result