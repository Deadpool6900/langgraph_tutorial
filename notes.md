# Core Concepts

LLm workflows
1. prompt chaining
2. Routing 
3. Parrallelization
3. Orchestrator workers
4. Evaluation Optimizer


## Graph Nodes & Edges
Graph in LangGraph is the complete workflow structure made of nodes and edges that controls how state and execution flow through an AI application.

Nodes: Individual steps/functions in a LangGraph workflow that perform a task or LLM operation.

Edges: Connections between nodes that define the flow and transition logic of execution.

State:
In LangGraph, State represents a shared memory that flows through your workflow, holding all the data points that are passed between nodes as the graph executes   
[it is a pydantic object or py object] 

Reducers : is a function that defines how updates from nodes are applied to the shared state


## Graph Execution model 
1. Graph defination 
2. compilation
3. Invocation
4. super Step execution


## Adding memory checkpoints

```python
from langgraph.checkpoint.memory import MemorySaver
checkpoint  = MemorySaver()

workflow = graph.compile(checkpoint)
```

& provide config while involing the graph node 

