# Technical Documentation: Week 1 — Async Foundations & Patterns

## 1. Structural Comparison: C# vs. Python OOP

| C# Paradigm (.NET 8) | Python Equivalent (PEP 484/3.12) | Architectural Role |
| :--- | :--- | :--- |
| `interface IAgent` or `abstract class` | `class BaseAgent(ABC)` | Strict contract compliance |
| `this` | `self` | Explicit instance reference |
| `public static` decorator | `@staticmethod` | Decoupled utility class methods |
| `Task<Dictionary<string, object>>` | `async def ... -> Dict[str, Any]` | Asynchronous, untyped payload parsing |
| `ArgumentException` | `ValueError` | Parameter bounds check |

## 2. Event Loop Lifecycle
Because Python relies on a single-threaded cooperative multitasking scheduler (`asyncio` loop), network calls (I/O bound tasks) yield context safely without thread context-switching overhead. CPU-bound calculations must be handled outside this loop.