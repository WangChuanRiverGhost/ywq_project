from pydantic import BaseModel

class New(BaseModel):

    title: str
    release_time: str
    source: str
    url: str
    maintext_path: str