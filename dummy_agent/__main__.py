from a2a.types import AgentCard, AgentSkill, AgentCapabilities
import uvicorn

def main():

    greeting_skill = AgentSkill(
        id='hello world',
        name='greeting skill',
        description='a skill that returns a greeting',
        tags=['greeting', 'hello world'],
        examples=['hy', 'hi', 'hello']
    )

    agent_card = AgentCard(
        name="Greeting Agent",
        description="an agent that returns a greeting",
        default_input_modes=['text'],
        default_output_modes=['text'],
        skills=[greeting_skill],
        version="1.0.0",
        capabilities=AgentCapabilities()
    )

    # request handlers
    from a2a.server.request_handlers import DefaultRequestHandlerV2
    from agent_exicutor import GreetingAgentExecutor
    from a2a.server.tasks import InMemoryTaskStore

    request_handler = DefaultRequestHandlerV2(
        agent_executor=GreetingAgentExecutor(),
        task_store=InMemoryTaskStore(),
        agent_card=agent_card
    )

    # server
    from a2a.server import A2AStarletteApplication

    server = A2AStarletteApplication(
        request_handler=request_handler,
        agent_card=agent_card
    )

    uvicorn.run(server.build(), host="0.0.0.0", port=9999)

if __name__ == "__main__":
    main()