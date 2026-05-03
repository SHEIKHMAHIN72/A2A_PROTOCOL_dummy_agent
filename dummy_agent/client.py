import httpx
import uuid
import asyncio
from a2a.client import A2ACardResolver, ClientFactory, ClientConfig
from a2a.types import TransportProtocol, Message, Role, Part, TextPart


BASE_URL="http://localhost:9999/"
PUBLIC_AGENT_CARD_PATH = "/.well-known/agent.json"

async def main():
    async with httpx.AsyncClient() as httpx_client:
        # get agents card
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=BASE_URL)
        agent_card = await resolver.resolve(PUBLIC_AGENT_CARD_PATH)
        print("agent card:", agent_card.model_dump_json(indent=2))

        #a2a client
        supported = [TransportProtocol.jsonrpc]
        factory = ClientFactory(
            ClientConfig(httpx_client=httpx_client, supported_transports=supported)
        )
        a2a_client = factory.build(agent_card)
        print("a2a client build sucessfully")

        # send message
        message = Message(
            role= Role.user,
            message_id=str(uuid.uuid4()),
            parts=[Part(root=TextPart(text="Hi how are you"))]

        )
        async for event in a2a_client.send(message):
            print('received event:', event.model_dump_json(indent=2))

if __name__ == "__main__":
    asyncio.run(main())