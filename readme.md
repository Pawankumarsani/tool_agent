# tool_agent

A minimal example of **tool calling / function calling** with the [Groq API](https://console.groq.com/), using `llama-3.3-70b-versatile` to decide when to invoke a Python function based on natural language input.

The agent supports two tools:
- **Calculator** — evaluates a math expression
- **Weather** — fetches current weather for a city via [wttr.in](https://wttr.in)

## How it works

1. The user types a natural language query (e.g. `"what's 5*2/3?"` or `"weather in Jaipur"`).
2. The query, along with a tool schema (JSON Schema describing the function's name, description, and parameters), is sent to the Groq chat completion endpoint.
3. The model decides whether a tool call is needed and, if so, returns the function name and arguments as structured JSON — it does **not** execute anything itself.
4. The local Python code parses those arguments and calls the actual function (`calculate` or `weather`).
5. The result is printed to the console.

## Project structure

```
tool_agent/
├── agents.py     # Defines tool schemas, calls Groq API, dispatches tool calls
├── tools.py      # Actual tool implementations (calculate, weather)
├── .env          # Holds your Groq API key (not committed)
└── README.md
```

## Setup

### 1. Clone / navigate to the project folder

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install groq python-dotenv requests
```

### 3. Add your Groq API key

Create a `.env` file in the project root:

```
tool_api=your_groq_api_key_here
```

Get a free API key from [console.groq.com](https://console.groq.com/keys).

## Usage

Run the agent:

```bash
python agents.py
```

You'll be prompted twice:

```
========Calculator=========
calculate: 12 * (4 + 3) / 2
expression: 12 * (4 + 3) / 2
result: 42.0

========Weather========
weather_info ?: weather in Delhi
city: Delhi
weather: Delhi: 🌦 +30°C
```

## Notes / known limitations

- `calculate()` uses Python's built-in `eval()` — fine for a learning project, but **not safe for untrusted input** in production (arbitrary code execution risk). A safer approach would use `ast.literal_eval` combined with a restricted expression parser, or a library like `numexpr`.
- Tool calls currently only handle `tool_calls[0]` — if the model returns multiple tool calls in one response, only the first is executed.
- No error handling around the Groq API call itself (e.g. missing/invalid API key, network failures).
- The model name `llama-3.3-70b-versatile` is hardcoded — check [Groq's model list](https://console.groq.com/docs/models) if it's deprecated in the future.

## Possible next steps

- Combine both tools into a single agent loop that picks whichever tool fits the query, instead of two separate hardcoded calls.
- Add a proper agent loop that feeds the tool result back to the model for a natural language final response.
- Replace `eval()` with a safe expression evaluator.
- Add basic tests for `tools.py`.