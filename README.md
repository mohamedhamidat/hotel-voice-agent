# Hotel Voice Agent

An AI-powered hotel receptionist that allows guests to interact with hotels through natural voice conversations.

Guests can ask questions about hotel facilities and policies, check room availability, and make reservations.

## Architecture

```text
                  Guest
                    |
                    v
              Web Frontend
                    |
                    v
               Hotel API
                    |
                    v
               LiveKit
                    |
                    v
              Voice Agent
                    |
                    v
                Hotel MCP
                    |
                    v
              Hotel Provider
```

## Project Structure

```text
hotel-voice-agent/
├── frontend/       # Guest web interface
├── hotel-api/      # Backend API and session management
├── hotel-agent/    # LiveKit voice agent
├── hotel-mcp/      # Hotel MCP tools and providers
└── README.md
```

## Technology

- Python and FastAPI
- LiveKit Agents
- Model Context Protocol (MCP)
- HTML, CSS and JavaScript
- uv for Python dependency management

## Development

Each component runs independently.

### Hotel MCP

```bash
cd hotel-mcp
uv sync
uv run hotel-mcp
```

### Hotel API

```bash
cd hotel-api
uv sync
uv run uvicorn hotel_api.main:app --reload --port 8001
```

### Hotel Agent

```bash
cd hotel-agent
uv sync
uv run python src/agent.py dev
```

### Frontend

Serve the `frontend/` directory using a local HTTP server.

## MVP

The initial implementation uses an in-memory mock hotel provider.

The architecture is designed to support integration with real hotel Property Management Systems (PMS) in the future.