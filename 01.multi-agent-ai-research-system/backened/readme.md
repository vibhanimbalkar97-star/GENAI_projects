venv             => Python virtual environment

.env             => Backend API keys

requirements.txt => Python dependencies, uv pip install -r requirements.txt

create venv      => uv venv

activate venv    => .venv\Scripts\activate

Tavily           => search agent

chatgroq         => LLM model

core/config.py   => Configuration
Purpose:          Load API keys and environment variables from .env.

core/llm.py      => LLM setup
Purpose:          Create the LLM once and reuse it in all agents and chains.