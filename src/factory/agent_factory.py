from src.agents.base_agent import BaseAgent
from src.agents.developer_agent import DeveloperAgent

class AgentFactory:
    """
    Creational Factory to abstract and standardize the instantiation of Agent objects.
    """

    @staticmethod
    def create_agent(agent_type: str, name: str) -> BaseAgent:
        """
        Factory method to instantiate an Agent based on the specified type.
        
        - 'agent_type' is a string identifier for the desired Agent subclass.
        - 'name' is the unique identifier for the Agent instance.
        - Returns an instance of BaseAgent or raises ValueError for unknown types.
        - '@staticmethod' means the method can be called without instantiating the factory.
          Equivalent to: public static BaseAgent CreateAgent(...) in C#
        """
        normalized_type = agent_type.strip().lower()
        if normalized_type == "developer":
            return DeveloperAgent(name)
        else:
            # Raising a ValueError is equivalent to throwing an ArgumentException in C#
            raise ValueError(f"Unrecognized agent type classification: '{agent_type}'")