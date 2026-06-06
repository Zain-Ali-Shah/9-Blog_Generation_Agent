from urllib import response

from src.states.blog_state import BlogState, Blog
from langchain_core.messages import SystemMessage, HumanMessage

class BlogNode:
    """
    A class to represent the blog node
    """
    
    def __init__(self, llm):
        self.llm = llm
        
    def title_creation(self, state: BlogState):
        """
        Create the title for the blog
        """
        # support both dict-like and Pydantic model state
        topic = None
        if hasattr(state, "topic"):
            topic = getattr(state, "topic")
        elif isinstance(state, dict):
            topic = state.get("topic")

        if topic:
            prompt = """
            You are an expert blog content writer. Use markdown formatting. Generate a blog title for the {topic}. The title should be creative and SEO friendly.
            """
            system_message = prompt.format(topic=topic)
            response = self.llm.invoke(system_message)
            return {"blog": {"title": response.content}}
        
    def content_generation(self,state:BlogState):
        # support both dict-like and Pydantic model state
        topic = None
        if hasattr(state, "topic"):
            topic = getattr(state, "topic")
        elif isinstance(state, dict):
            topic = state.get("topic")

        # retrieve existing title if present
        title = None
        if hasattr(state, "blog") and getattr(state, "blog"):
            b = getattr(state, "blog")
            if isinstance(b, dict):
                title = b.get("title")
            else:
                title = getattr(b, "title", None)
        elif isinstance(state, dict):
            title = state.get("blog", {}).get("title")

        if topic and title:
            system_prompt = """You are expert blog writer. Use Markdown formatting.
            Generate a detailed blog content with detailed breakdown for the {topic}"""
            system_message = system_prompt.format(topic=topic)
            response = self.llm.invoke(system_message)
            return {"blog": {"title": title, "content": response.content}}
        
    def translation(self,state:BlogState):
        """
        Translate the content to the specified language.
        """
        translation_prompt="""
        Translate the following content into {current_language}.
        - Maintain the original tone, style, and formatting.
        - Adapt cultural references and idioms to be appropriate for {current_language}.

        ORIGINAL CONTENT:
        {blog_content}

        """
        print(state["current_language"])
        blog_title=state["blog"]["title"]
        blog_content=state["blog"]["content"]
        blog_title_message=[
            HumanMessage(translation_prompt.format(current_language=state["current_language"], blog_content=blog_title))
        ]
        blog_content_message=[
            HumanMessage(translation_prompt.format(current_language=state["current_language"], blog_content=blog_content))
        ]
        
        # transaltion_content = self.llm.with_structured_output(Blog).invoke(messages)

        # return {
        #     "blog": transaltion_content
        # }
        translated_blog_title = self.llm.invoke(blog_title_message).content
        translated_blog_content = self.llm.invoke(blog_content_message).content
        return {
            "blog": Blog(
                title=translated_blog_title,
                content=translated_blog_content
            )
        }
    
    def route(self, state: BlogState):
        return {"current_language": state.current_language }
    
    def route_decision(self, state: BlogState):
        """
        Route the content to the respective translation function.
        """
        if state.current_language == "urdu":
            return "urdu"
        elif state.current_language == "french": 
            return "french"
        else:
            return state.current_language
            