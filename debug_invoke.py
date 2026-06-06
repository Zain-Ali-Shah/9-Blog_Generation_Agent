from src.graphs.graph_builder import GraphBuilder

class DummyLLM:
    def invoke(self, msg):
        class R:
            def __init__(self, c):
                self.content = c
        text = str(msg)
        if 'title' in text.lower():
            return R('Dummy Title')
        return R('Dummy Content')

G = GraphBuilder(DummyLLM())
graph = G.setup_graph('topic')
print('Graph compiled:', graph)
try:
    result = graph.invoke({'topic':'Agentic AI'})
    print('Invoke returned type:', type(result))
    print('Invoke returned:', result)
except Exception as e:
    print('Error:', type(e).__name__, e)

from src.nodes.blog_node import BlogNode
from src.states.blog_state import BlogState

bn = BlogNode(DummyLLM())
print('\nDirect node calls:')
print('title_creation output (dict input):', bn.title_creation({'topic':'Agentic AI'}))
print('title_creation output (BlogState):', bn.title_creation(BlogState(topic='Agentic AI')))

state_with_title = {'topic':'Agentic AI', 'blog': {'title':'Dummy Title'}}
print('content_generation output (dict input with title):', bn.content_generation(state_with_title))
print('content_generation output (BlogState with title):', bn.content_generation(BlogState(topic='Agentic AI', blog={'title':'Dummy Title'})))
