# aiagent

A starter Python project for experimenting with AI agents. Currently, it sends a
single prompt to OpenRouter using the OpenAI Python SDK, then prints the response
and token usage.

## Requirements

- Python 3.14 or newer
- `uv` for dependency management
- An OpenRouter API key

## Setup

From the project directory, install the dependencies:

```sh
uv sync --locked
```

Create your local environment file:

```sh
cp .env.example .env
```

Add your OpenRouter API key to `.env`:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

The `.env` file is ignored by Git. Keep real API keys out of source code and
commits.

## Run

```sh
uv run main.py
```

The script uses `openrouter/free` and a sample prompt about learning backend
development. Edit the model and message in `main.py` to experiment. Running the
script sends the prompt to OpenRouter and requires an internet connection and a
valid API key.

## Project files

- `main.py`: API client setup and the example request.
- `pyproject.toml`: project metadata and dependencies.
- `uv.lock`: locked dependency versions for reproducible setup.
- `.env.example`: environment variable template.
