from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseAgent(ABC):
    """
    Abstract Base Class (ABC) serving as the contract for all system Agents.
    Equivalent to : public abstract class BaseAgent in C#
    """

    def __init__(self, name:str) -> None:
        """
        The Constructor. 
        - 'self' is an explicit reference to the instance (identical to C#'s implicit 'this').
        - ': str' is a PEP 484 static type hint.
        - '-> None' declares the return type of the constructor is void/None.
        """
        self.name: str = name  # Instantiates a public instance property

    @abstractmethod
    async def execute_task(self, task_input: str) -> Dict[str, Any]:
        """
        Abstract asynchronous execution block. Must be implemented by subclasses.
        
        - 'async def' defines a coroutine. Equivalent to returning a Task<T> in C#.
        - 'Dict[str, Any]' represents key-value pairs of strings and dynamic types.
          Equivalent to: Task<Dictionary<string, object>> in C#.
        """
        pass