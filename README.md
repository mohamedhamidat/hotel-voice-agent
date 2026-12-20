# Hotel Booking Platform

This is a monorepo for an AI-powered, multi-tenant hotel booking platform with voice conversations.

## Components

- `frontend`: Hotel booking interface and voice interaction
- `hotel-api`: FastAPI, guest authentication, session creation and LiveKit dispatch
- `hotel-agent`: LiveKit voice agent, conversation handling and MCP client
- `hotel-mcp`: Hotel tools, provider abstraction and hotel operations

## Architecture

The platform consists of independent components that can be run separately:

1. **frontend** - React application for user interface
2. **hotel-api** - FastAPI backend service
3. **hotel-agent** - LiveKit voice agent implementation
4. **hotel-mcp** - Hotel tools and provider abstraction layer

Each component maintains its own dependencies and configuration.

