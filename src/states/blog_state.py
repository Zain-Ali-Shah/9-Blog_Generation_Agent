from typing import Optional
from pydantic import BaseModel, Field

class Blog(BaseModel):
    title: Optional[str] = Field(None, description="The title of the blog post")
    content: Optional[str] = Field(None, description="The main content of the blog post")
    
class BlogState(BaseModel):
    topic: Optional[str] = None
    blog: Optional[Blog] = None
    current_language: Optional[str] = None