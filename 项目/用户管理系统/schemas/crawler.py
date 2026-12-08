from pydantic import BaseModel

class Crawler(BaseModel):

    title: str
    url: str
    source: str
     