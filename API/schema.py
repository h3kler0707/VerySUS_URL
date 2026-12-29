from pydantic import BaseModel

class urlResponse(BaseModel):
    url:str

class registerRequest(BaseModel):
    source_url : str
    custom_name: str