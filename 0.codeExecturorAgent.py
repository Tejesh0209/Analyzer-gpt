from autogen_agentchat.agents import CodeExecutorAgent
import asyncio
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from autogen_agentchat.messages import TextMessage
from autogen_core import CancellationToken


async def main():
    # Create Docker executor
    docker_executor = DockerCommandLineCodeExecutor(
        work_dir='/tmp',
        timeout=120
    )

    # Create cancellation token
    token = CancellationToken()

    # Create the agent and attach the docker executor
    code_executor_agent = CodeExecutorAgent(
        name='CodeExecutorAgent',
        code_executor=docker_executor  # pass the actual executor instance
    )

    # Message to be executed
    task = TextMessage(
        content='''```python
print("Hello, World")
```''',
        source='user'
    )

    # Start the docker executor
    await docker_executor.start()

    # Send message to the agent and get result
    result = await code_executor_agent.on_messages(
        messages=[task],
        cancellation_token=token
    )

    print("The result is:", result)

    # Gracefully stop the Docker executor to avoid shutdown errors
    await docker_executor.stop()


if __name__ == '__main__':
    asyncio.run(main())
