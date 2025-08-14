# CUA Runner CLI

Simple command-line interface for the **CUA-sdk** package. Automate any computer task using AI.

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- [uv](https://docs.astral.sh/uv/) package manager
- CUA API key

### Installation

1. **Navigate to the project:**
   ```bash
   cd cua-runner
   ```

2. **Install dependencies:**
   ```bash
   uv sync
   ```

3. **Set up environment variables:**
   ```bash
   cp env.example .env
   # Edit .env and add your CUA_API_KEY
   ```

4. **Install playwright browsers:**
   ```bash
   uv run playwright install
   ```

### Your First Automation

```bash
uv run cua-demo run-task "Search for Python tutorials on Google"
```

## 📋 CLI Commands

### Run a Single Task
```bash
uv run cua-demo run-task "Go to GitHub and search for AI projects"
```

With options:
```bash
uv run cua-demo run-task "Browse Amazon for headphones" \
  --provider claude \
  --starting-url "https://amazon.com" \
  --save-screenshots
```

### Interactive Mode
```bash
uv run cua-demo interactive
```
Prompts you for task, provider, and starting URL.

### See Example Tasks
```bash
uv run cua-demo examples
```

### Health Check
```bash
uv run cua-demo health
```

### Help
```bash
uv run cua-demo --help
uv run cua-demo run-task --help
```

## 🤖 AI Providers

- **claude** (recommended) - Anthropic's Claude
- **openai** - OpenAI GPT-4 Vision  
- **browseruse** - Specialized browser automation

## 🖥️ How It Works

- **Browser runs locally** - You can watch automation happen!
- **AI runs remotely** - Decision making happens on CUA servers
- **Screenshots saved** - Automatically saved to `screenshots/` folder

## 🎯 Example Tasks

### Web Search & Research
```bash
uv run cua-demo run-task "Search for 'machine learning tutorials' on Google"
uv run cua-demo run-task "Find the latest news about AI on BBC"
uv run cua-demo run-task "Look up Python documentation"
```

### E-commerce
```bash
uv run cua-demo run-task "Search for wireless headphones on Amazon"
uv run cua-demo run-task "Browse laptops on Best Buy"
uv run cua-demo run-task "Find running shoes on Nike's website"
```

### Social Media & Tech
```bash
uv run cua-demo run-task "Check trending topics on Twitter"
uv run cua-demo run-task "Browse latest posts on Hacker News"
uv run cua-demo run-task "Look for Python jobs on Stack Overflow"
```

### Development
```bash
uv run cua-demo run-task "Search for Python libraries on PyPI"
uv run cua-demo run-task "Browse AI repositories on GitHub"
uv run cua-demo run-task "Check documentation on MDN"
```

## ⚙️ Configuration

### Environment Variables

Edit your `.env` file:

```bash
# Required
CUA_API_KEY=your-api-key-here

# Optional
CUA_BASE_URL=https://cua-backend-p80x.onrender.com
```

### Command Options

- `--provider` - AI provider (claude, openai, browseruse)
- `--starting-url` - URL to start browser on
- `--save-screenshots` / `--no-save-screenshots` - Save screenshots

## 🚨 Troubleshooting

**"CUA_API_KEY not found"**
```bash
cp env.example .env
# Edit .env and add your API key
```

**"Playwright browsers not installed"**
```bash
uv run playwright install
```

**"Connection error"**
```bash
uv run cua-demo health
```

## 📸 Screenshots

Screenshots are automatically saved to:
```
screenshots/
└── Task_Name_20250812_143022/
    ├── screenshot_001.png
    ├── screenshot_002.png
    └── ...
```

## 💡 Tips

- Use **interactive mode** (`uv run cua-demo interactive`) for multiple tasks
- **Watch the browser** - automation happens in real-time!
- Use **Ctrl+C** to stop a running task
- Screenshots help debug what the AI is seeing

---

**Happy Automating! 🤖✨**