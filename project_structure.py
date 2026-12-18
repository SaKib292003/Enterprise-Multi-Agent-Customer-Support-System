
from pathlib import Path

ROOT = Path.cwd()

DIRECTORIES = [
    "app",
    "app/agents",
    "app/services",
    "app/static",
    "app/templates",
    "data",
    "docs",
    "rails",
    ".vscode",
]

FILES = [
    ".env",
    ".gitignore",
    ".vscode/settings.json",

    "app/agents/workflow.py",
    "app/config.py",
    "app/db.py",
    "app/main.py",

    "app/services/aws_client.py",
    "app/services/facts.py",
    "app/services/guardrails.py",
    "app/services/llm.py",
    "app/services/memory.py",

    "app/static/app.js",
    "app/static/style.css",

    "app/templates/index.html",
    "app/__init__.py",

    "data/orders.json",
    "data/policies.json",

    "docs/Enterprise_Multi_Agent_Support_Architecture.png",
    "docs/Enterprise_Multi_Agent_Customer_Support_Doc.md",
    "docs/Enterprise_Multi_Agent_Implementation_Order.md",

    "rails/config.yml",
    "rails/rails.co",
]

# Create directories
for directory in DIRECTORIES:
    path = ROOT / directory
    path.mkdir(parents=True, exist_ok=True)
    print(f"Directory created: {directory}")

# Create files
for file in FILES:
    path = ROOT / file
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.touch()
        print(f"File created: {file}")
    else:
        print(f"Already exists: {file}")

print("\nProject structure created successfully!")
