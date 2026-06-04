# LangSmith in this RAG app

## What LangSmith does here

LangSmith is an **observability and tracing** platform for LLM apps.
Every time the pipeline runs, LangSmith records a tree of "runs" — one
node per function — showing inputs, outputs, latency, and errors.
You see the full call chain in a dashboard without adding any logging code.

---

## Setup (one-liner)

```python
from langsmith import traceable
```

LangSmith reads credentials from `.env` (via `python-dotenv`):
<br>
LANGCHAIN_ENDPOINT='https://api.smith.langchain.com' <br>
LANGCHAIN_API_KEY=<your key> <br>
LANGCHAIN_TRACING_V2=true          # enables tracing <br>
LANGCHAIN_PROJECT=my-rag-project   # groups runs in the UI <br>

No other SDK calls are needed — decoration + env vars is the entire
integration.

---

## How tracing works: `@traceable`

Wrapping a function with `@traceable` tells LangSmith:

> "Record this function as a named span — capture its arguments,
> return value, latency, and any exception."

```python
@traceable(name="load_pdf")
def load_pdf(path: str):
    return PyPDFLoader(path).load()
```

| Parameter | What it does |
|-----------|-------------|
| `name`    | Human-readable label in the trace UI |
| `tags`    | Filter/group runs in the dashboard (e.g. `["index"]`) |

---

## The trace tree

Functions decorated with `@traceable` automatically nest into a
**parent → child** hierarchy based on the Python call stack.

    pdf_rag_full_run          ← root (one trace per question)
    ├── setup_pipeline        ← tagged ["setup"]
    │   ├── load_index        ← cache hit path  (tagged ["index"])
    │   └── build_index       ← cache miss path (tagged ["index"])
    │       ├── load_pdf
    │       ├── split_documents
    │       └── build_vectorstore
    └── pdf_rag_query         ← LangChain chain (auto-traced by LangChain)

The **root** trace is always the outermost `@traceable` function that
was called — here that's `pdf_rag_full_run`.


## LangChain chain: auto-tracing

The retrieval chain at the end of the pipeline is built with LangChain
primitives (`RunnableParallel`, `ChatPromptTemplate`, `ChatOpenAI`, etc.).
LangChain has **built-in LangSmith integration** — when tracing is
enabled, every `.invoke()` call on a chain is automatically traced
without any extra decoration.

The run name and metadata are passed directly into `.invoke()`:

```python
chain.invoke(
    question,
    config={
        "run_name": "pdf_rag_query",   # label shown in LangSmith
        "tags": ["qa"],                # searchable tag
        "metadata": {"k": 4}          # arbitrary key/value attached to the run
    }
)
```

`metadata` is useful for storing retrieval parameters (like `k=4`) so
you can filter and compare runs by config in the dashboard.

---

## What you see in the LangSmith UI

For each run LangSmith records:

- **Inputs / outputs** — function args and return values (or chain
  input/output text)
- **Latency** — wall-clock time per span and total
- **Tokens** — prompt + completion counts for every LLM call
- **Tags & metadata** — for filtering across many runs
- **Errors** — full stack trace if a span throws

---

## Key takeaways

1. `@traceable` is the only import you need — one decorator per function.
2. Nesting is automatic — call a `@traceable` function from inside
   another and it becomes a child span.
3. LangChain chains self-report to LangSmith when
   `LANGCHAIN_TRACING_V2=true` is set.
4. `config={"run_name": ..., "tags": ..., "metadata": ...}` inside
   `.invoke()` is how you annotate a chain run.
5. Nothing else in the code (FAISS, PDF loading, embeddings) is
   LangSmith-specific — it's purely observability layered on top.

---
### how to add tracing to py fns 
```python
   @traceable(name="sayhifn")
   def sayhi(inputs):
      print("hi")
      return inputs

   sayhi = RunnableLambda(sayhi)

```

### Adding thread id to the trace

```python
    CONFIG = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "run_name": "chat_turn",
        "metadata": {"thread_id": st.session_state["thread_id"]},
    }
```