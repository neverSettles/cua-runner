#!/usr/bin/env python3
"""
CLI Interface for CUA-sdk Examples

This script provides a command-line interface for running
various CUA-sdk automation tasks.
"""

import asyncio
import os
import sys
import base64
from typing import Optional
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

# Add the CUA-sdk to Python path
sdk_path = Path(__file__).parent.parent.parent / "CUA-sdk"
sys.path.insert(0, str(sdk_path))

from cua_sdk.api import run as cua_run, Provider

# Load environment variables
load_dotenv()

app = typer.Typer(help="🤖 CUA-sdk CLI - Computer Use Agent Examples")
console = Console()


def get_cua_proxy() -> tuple[Optional[str], Optional[str]]:
    """Return (CUA_API_KEY, CUA_BASE_URL) if present; None/None for direct mode."""
    return os.getenv("CUA_API_KEY"), os.getenv("CUA_BASE_URL")


def save_screenshot_files(screenshots: list[str], task_name: str) -> list[str]:
    """Save base64 screenshots to files and return file paths."""
    if not screenshots:
        return []
    
    # Create screenshots directory
    screenshots_dir = Path("screenshots")
    screenshots_dir.mkdir(exist_ok=True)
    
    # Create task-specific subdirectory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    task_dir = screenshots_dir / f"{task_name}_{timestamp}"
    task_dir.mkdir(exist_ok=True)
    
    saved_paths = []
    
    for i, screenshot_b64 in enumerate(screenshots):
        try:
            # Decode base64 image
            image_data = base64.b64decode(screenshot_b64)
            
            # Save to file
            filename = f"screenshot_{i+1:03d}.png"
            file_path = task_dir / filename
            
            with open(file_path, "wb") as f:
                f.write(image_data)
            
            saved_paths.append(str(file_path))
            
        except Exception as e:
            console.print(f"❌ Error saving screenshot {i+1}: {e}")
    
    return saved_paths


@app.command()
def run_task(
    task: str = typer.Argument(..., help="Description of the task to perform"),
    provider: str = typer.Option("claude", help="AI provider to use (claude, openai, browseruse)"),
    starting_url: Optional[str] = typer.Option(None, help="URL to start the browser on"),

    save_screenshots: bool = typer.Option(True, help="Save screenshots to files"),

    telemetry_upload_remote: bool = typer.Option(True, help="Upload telemetry to remote backend (/events)"),
    telemetry_save_local: bool = typer.Option(True, help="Save telemetry locally as JSONL"),
    telemetry_local_path: Optional[str] = typer.Option(None, help="Path to local telemetry JSONL file"),
    telemetry_local_app_url: Optional[str] = typer.Option(None, help="Local telemetry app URL (e.g. http://localhost:4317)"),
):
    """Run a single automation task."""
    console.print(Panel.fit("🚀 Running CUA Task", style="bold blue"))
    
    # Optional proxy (CUA_API_KEY + CUA_BASE_URL). If absent, SDK uses direct mode
    cua_api_key, cua_base_url = get_cua_proxy()
    
    # Validate provider
    try:
        provider_enum = Provider(provider.lower())
    except ValueError:
        console.print(f"❌ [red]Invalid provider: {provider}[/red]")
        console.print("✅ Valid providers: claude, openai, browseruse")
        raise typer.Exit(1)
    
    async def run():
        try:
            console.print(f"🎯 Task: {task}")
            console.print(f"🤖 Provider: {provider}")
            if starting_url:
                console.print(f"🔗 Starting URL: {starting_url}")
            console.print("🖥️  Using local browser with remote AI")
            
            # Default local app URL if not provided
            local_app_url = telemetry_local_app_url or os.getenv("CUA_LOCAL_APP_URL") or "http://localhost:4317"

            result = await cua_run(
                task=task,
                model=provider,
                starting_url=starting_url,
                base_url=cua_base_url,
                cua_api_key=cua_api_key,
                telemetry_upload_remote=telemetry_upload_remote,
                telemetry_save_local=telemetry_save_local,
                telemetry_local_path=telemetry_local_path,
                telemetry_local_app_url=local_app_url,
            )
            
            if result.success:
                console.print("✅ [green]Task completed successfully![/green]")
                console.print(f"📝 Summary: {result.summary}")
                console.print(f"📸 Screenshots: {len(result.screenshots)}")
                console.print(f"💬 Final message: {result.final_message}")
                
                # Save screenshots if requested
                if save_screenshots and result.screenshots:
                    task_name = task.replace(" ", "_")[:30]
                    saved_paths = save_screenshot_files(result.screenshots, task_name)
                    if saved_paths:
                        console.print(f"💾 Screenshots saved: {len(saved_paths)} files")
            else:
                console.print("❌ [red]Task failed[/red]")
                if result.error:
                    console.print(f"🚨 Error: {result.error}")
                    
        except Exception as e:
            console.print(f"❌ [red]Error: {e}[/red]")
            raise typer.Exit(1)
    
    asyncio.run(run())


@app.command()
def interactive():
    """Start an interactive session to run multiple tasks."""
    console.print(Panel.fit("🎮 Interactive CUA Session", style="bold cyan"))
    
    # Optional proxy (CUA_API_KEY + CUA_BASE_URL)
    cua_api_key, cua_base_url = get_cua_proxy()
    
    console.print("Welcome to the interactive CUA session!")
    console.print("Type tasks and watch them get automated. Type 'quit' to exit.")
    
    while True:
        try:
            # Get task from user
            task = Prompt.ask("\n🎯 Enter a task")
            if task.lower() in ['quit', 'exit', 'q']:
                break
            
            # Get provider
            provider = Prompt.ask(
                "🤖 Choose provider",
                choices=["claude", "openai", "browseruse"],
                default="claude"
            )
            
            # Note about browser mode
            console.print("🖥️  [blue]Using local browser with remote AI processing[/blue]")
            
            # Ask for starting URL
            starting_url = Prompt.ask("🔗 Starting URL (optional)", default="")
            starting_url = starting_url if starting_url else None
            
            async def run():
                try:
                    console.print("🚀 [green]Running task...[/green]")
                    result = await cua_run(
                        task=task,
                        model=provider,
                        starting_url=starting_url,
                        base_url=cua_base_url,
                        cua_api_key=cua_api_key,
                        telemetry_upload_remote=True,
                        telemetry_save_local=True,
                        telemetry_local_app_url=(os.getenv("CUA_LOCAL_APP_URL") or "http://localhost:4317"),
                    )
                    
                    if result.success:
                        console.print("✅ [green]Success![/green]")
                        console.print(f"📝 {result.summary}")
                        console.print(f"📸 Screenshots: {len(result.screenshots)}")
                    else:
                        console.print("❌ [red]Failed[/red]")
                        if result.error:
                            console.print(f"🚨 {result.error}")
                            
                except Exception as e:
                    console.print(f"❌ [red]Error: {e}[/red]")
            
            asyncio.run(run())
            
        except KeyboardInterrupt:
            console.print("\n👋 Goodbye!")
            break
        except Exception as e:
            console.print(f"❌ [red]Error: {e}[/red]")


@app.command()
def examples():
    """Show example tasks you can try."""
    console.print(Panel.fit("💡 CUA-sdk Example Tasks", style="bold yellow"))
    
    example_tasks = [
        {
            "category": "🔍 Web Search",
            "tasks": [
                "Search for 'Python programming' on Google",
                "Find the latest news about artificial intelligence",
                "Look up the weather forecast for San Francisco"
            ]
        },
        {
            "category": "🛒 E-commerce",
            "tasks": [
                "Go to Amazon and search for wireless headphones",
                "Browse laptops on Best Buy and compare prices",
                "Find running shoes on Nike's website"
            ]
        },
        {
            "category": "📚 Research",
            "tasks": [
                "Look up information about quantum computing on Wikipedia",
                "Find Python tutorials on GitHub",
                "Research machine learning courses on Coursera"
            ]
        },
        {
            "category": "📱 Social & Tech",
            "tasks": [
                "Check trending topics on Twitter",
                "Browse latest posts on Hacker News",
                "Look for Python jobs on Stack Overflow Jobs"
            ]
        }
    ]
    
    for category_info in example_tasks:
        console.print(f"\n{category_info['category']}")
        for task in category_info['tasks']:
            console.print(f"  • {task}")
    
    console.print("\n💡 [green]Try running any of these with:[/green]")
    console.print("   cua-demo run-task \"<task description>\"")
    console.print("\n🎮 [blue]Or start an interactive session:[/blue]")
    console.print("   cua-demo interactive")


@app.command()
def health():
    """Check if the CUA service is healthy."""
    console.print("🏥 Checking CUA service health...")
    
    cua_api_key, cua_base_url = get_cua_proxy()
    
    async def check():
        # Legacy health check removed or can be re-wired if needed
        return
        
        try:
            is_healthy = await client.health_check()
            if is_healthy:
                console.print("✅ [green]CUA service is healthy![/green]")
            else:
                console.print("❌ [red]CUA service is not responding[/red]")
                raise typer.Exit(1)
        except Exception as e:
            console.print(f"❌ [red]Health check failed: {e}[/red]")
            raise typer.Exit(1)
    
    asyncio.run(check())


if __name__ == "__main__":
    app()
