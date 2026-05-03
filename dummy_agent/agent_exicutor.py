import asyncio



class GreetingAgent():
    """Greeting agents thats returns an greeting"""

    async def invoke(self) -> str:
        return "HI everyone i am sheikh.M"
    
import uuid
from a2a.types import Message, Role, Part
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue


class GreetingAgentExecutor(AgentExecutor):

    def __init__(self):
        self.agent = GreetingAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        result = await self.agent.invoke()

        message = Message(
            Role.agent,
            str(uuid.uuid4()),
            Part(content=result)
        )

        await event_queue.enqueue_event(message)

    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise Exception("Cancel not supported")

"""async def main():
    agent = GreetingAgent()
    greeting = await agent.invoke()
    print(greeting)

if __name__ == "__main__":
    asyncio.run(main())

"""