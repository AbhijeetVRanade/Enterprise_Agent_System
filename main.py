import asyncio
from src.factory.agent_factory import AgentFactory

async def main() -> None:
    """
    Asynchronous Host program. 
    Equivalent to: static async Task Main(string[] args) in C#
    """
    print("==================================================")
    print("[Host] Initializing Polyglot Multi-Agent Fabric...")

    # 1. Resolve agent creation through our Creational Factory
    agent = AgentFactory.create_agent(agent_type="developer", name="Dev-Core-01")

    # 2. Setup mock target instructions
    mock_task = "Create a standard .NET 8 Web API endpoint with ILogger"

    # 3. Await asynchronous execution without thread-blocking
    print(f"[Host] Dispatching payload to pipeline executor: '{agent.name}'")
    result = await agent.execute_task(mock_task)

    # 4. Parse output payload
    print("\n[Host] Execution Complete. Parsed Telemetry:")
    print(f"  - Executor: {result['agent_name']} ({result['role']})")
    print(f"  - Status  : {result['status']}")
    print(f"  - Output  : {result['output_payload']}")
    print("==================================================")

if __name__ == "__main__":
    # This bootstrap construct ensures main() is only invoked if this file
    # is executed directly (python main.py), rather than imported.
    # It initializes the central single-threaded event loop.
    asyncio.run(main())