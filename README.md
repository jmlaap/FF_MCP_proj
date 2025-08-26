# FF_MCP_proj - Fantasy Injury Analysis

A Python system that fetches sports injury data from ESPN using a FastAPI server and multi-agent client.

## Quick Start

### 1. Setup
```bash
# Clone and navigate to project
git clone <your-repo-url>
cd FF_MCP_proj

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Server
```bash
# Make sure you're in the project root directory
python -m uvicorn mcp_server.server:app --reload --host 0.0.0.0 --port 8000
```

**Important:** Run this from the project root, not from inside `mcp_server/`

### 3. Run Client
```bash
# In a new terminal (keep server running)
python client/main.py
```

## Troubleshooting

**Import Error**: Make sure you're running from project root directory
**Port in use**: `lsof -ti:8000 | xargs kill -9`

---