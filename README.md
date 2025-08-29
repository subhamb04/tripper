# Tripper - AI-Powered Travel Planning Crew

Welcome to **Tripper**, a multi-agent AI system powered by [CrewAI](https://crewai.com) that analyzes your preferences and creates personalized travel recommendations and detailed itineraries. This project uses intelligent AI agents that collaborate to understand your personality and suggest the perfect travel destination with a comprehensive travel plan.

## 🌟 Features

- **Personality Analysis**: Analyzes user preferences to understand travel personality
- **Smart Recommendations**: Suggests one perfect travel destination based on your preferences
- **Detailed Itineraries**: Creates comprehensive day-wise travel plans
- **Multi-Agent Collaboration**: Uses specialized AI agents working together
- **Hierarchical Process**: Manager agent coordinates the workflow

## 🏗️ Project Structure

```
tripper/
├── src/tripper/
│   ├── config/
│   │   ├── agents.yaml      # Agent configurations
│   │   └── tasks.yaml       # Task definitions
│   ├── tools/
│   │   └── custom_tool.py   # Custom tools for agents
│   ├── crew.py              # Crew definition and setup
│   └── main.py              # Entry point
├── knowledge/
│   └── user_preference.txt  # Sample user preferences
├── memory/                  # Long-term memory storage
├── tests/                   # Test files
├── pyproject.toml          # Project configuration
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

- **Python**: Version >=3.10 and <3.14
- **UV Package Manager**: For dependency management
- **API Key**: Google Gemini API key (the project uses Gemini 2.0 Flash)

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd tripper
```

### 2. Install UV Package Manager

If you don't have UV installed:

```bash
pip install uv
```

### 3. Install Dependencies

Install project dependencies using UV:

```bash
uv sync
```

Alternatively, you can use the CrewAI CLI:

```bash
crewai install
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory:

```bash
# Create .env file
touch .env
```

Add your Google Gemini API key to the `.env` file:

```env
# Google Gemini API Configuration
GOOGLE_API_KEY=your_google_gemini_api_key_here

# Optional: Other API keys if you plan to use different LLMs
# OPENAI_API_KEY=your_openai_api_key_here
```

> **Note**: This project is configured to use Google Gemini 2.0 Flash. You can get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey).

### 5. Customize Your Preferences (Optional)

Edit the user preferences in `src/tripper/main.py`:

```python
user_preference = """
    Your travel preferences and personality description here...
"""

home_town = "Your City, State/Province, Country"
```

## 🎯 Running the Project

### Option 1: Using CrewAI CLI (Recommended)

```bash
crewai run
```

### Option 2: Using UV

```bash
uv run tripper
```

### Option 3: Using Python directly

```bash
# Activate the virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run the project
python src/tripper/main.py
```

## 📋 Available Commands

The project includes several predefined commands in `pyproject.toml`:

```bash
# Run the main crew
uv run tripper
# or
uv run run_crew

# Train the crew (if implemented)
uv run train

# Replay previous runs (if implemented)
uv run replay

# Run tests (if implemented)
uv run test
```

## 🤖 Understanding the Agents

### 1. Trip Recommender Agent
- **Role**: Tourist Spot Recommender
- **Goal**: Analyze user preferences and recommend one perfect destination
- **LLM**: Google Gemini 2.0 Flash

### 2. Trip Planner Agent
- **Role**: Travel Itinerary Creator
- **Goal**: Create detailed travel plans and itineraries
- **LLM**: Google Gemini 2.0 Flash

### 3. Manager Agent
- **Role**: Workflow Coordinator
- **Goal**: Manage agent collaboration and task delegation
- **LLM**: Google Gemini 2.0 Flash

## 📝 Output

The system will generate:
1. A recommended travel destination based on your preferences
2. A detailed travel plan saved as `output/travel_plan.md`
3. Console output showing the collaboration between agents

## ⚙️ Configuration

### Agents Configuration (`src/tripper/config/agents.yaml`)

Customize agent roles, goals, and backstories. You can:
- Modify agent personalities
- Change LLM models
- Adjust agent capabilities

### Tasks Configuration (`src/tripper/config/tasks.yaml`)

Define what each agent should accomplish:
- Task descriptions
- Expected outputs
- Task dependencies
- Output file locations

### Crew Setup (`src/tripper/crew.py`)

Configure how agents work together:
- Process type (currently hierarchical)
- Memory settings
- Verbose output
- Manager delegation

## 🔧 Customization

### Adding New Agents

1. Define the agent in `config/agents.yaml`
2. Add the agent method in `crew.py`
3. Create corresponding tasks in `config/tasks.yaml`
4. Add task methods in `crew.py`

### Using Different LLMs

You can change the LLM for any agent by modifying the `llm` field in `agents.yaml`:

```yaml
your_agent:
  role: >
    Your agent role
  goal: >
    Your agent goal
  backstory: >
    Your agent backstory
  llm: openai/gpt-4  # Change this to your preferred model
```

Supported LLM formats:
- `openai/gpt-4`
- `openai/gpt-3.5-turbo`
- `gemini/gemini-pro`
- `gemini/gemini-2.0-flash`
- `anthropic/claude-3`

### Adding Custom Tools

1. Create tools in `src/tripper/tools/custom_tool.py`
2. Import and assign tools to agents in `crew.py`

## 🧪 Development

### Project Structure

The project follows CrewAI best practices:
- **Separation of Concerns**: Agents, tasks, and tools are clearly separated
- **Configuration-Driven**: YAML files for easy customization
- **Modular Design**: Easy to extend and modify

### Adding Tests

Create test files in the `tests/` directory:

```bash
# Run tests (when implemented)
uv run test
```

## 🐛 Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure your `.env` file contains the correct API key
2. **Python Version**: Make sure you're using Python >=3.10 and <3.14
3. **Dependencies**: Run `uv sync` to ensure all dependencies are installed
4. **Path Issues**: Run commands from the project root directory

### Getting Help

- Check the [CrewAI Documentation](https://docs.crewai.com)
- Visit the [CrewAI GitHub Repository](https://github.com/joaomdmoura/crewai)
- Join the [CrewAI Discord Community](https://discord.com/invite/X4JWnZnxPb)

---

**Happy Travels! 🌍✈️**

Let Tripper's AI agents help you discover your next perfect destination based on your unique personality and preferences.