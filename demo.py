#!/usr/bin/env python3
"""
ScriptMate Demo Script

Demonstrates ScriptMate's main features
"""

import subprocess
import time


def run_command(cmd: str, description: str = "") -> None:
    """Run command and display results"""
    if description:
        print(f"\n{'='*60}")
        print(f"Demo: {description}")
        print(f"Command: {cmd}")
        print('='*60)
    
    try:
        result = subprocess.run(
            cmd, 
            shell=True, 
            capture_output=True, 
            text=True,
            timeout=30
        )
        
        if result.stdout:
            print("Output:")
            print(result.stdout)
        
        if result.stderr:
            print("Error:")
            print(result.stderr)
            
        if result.returncode != 0:
            print(f"Command execution failed, return code: {result.returncode}")
            
    except subprocess.TimeoutExpired:
        print("Command execution timeout")
    except Exception as e:
        print(f"Error occurred while executing command: {e}")
    
    time.sleep(2)


def main():
    """Main demo function"""
    print("🤖 ScriptMate Feature Demo")
    print("=" * 60)
    
    # Check if installed
    try:
        import scriptmate
        print(f"✅ ScriptMate installed, version: {scriptmate.__version__}")
    except ImportError:
        print("❌ ScriptMate not installed, please run: pip install -e .")
        return
    
    # Demo various features
    demos = [
        ("uv run scriptmate --version", "Show version information"),
        ("uv run scriptmate info", "Show system information"),
        ("uv run scriptmate config show", "Show configuration information"),
        ("uv run scriptmate --help", "Show help information"),
        ("uv run scriptmate config --help", "Show config command help"),
    ]
    
    for cmd, desc in demos:
        run_command(cmd, desc)
    
    print("\n" + "="*60)
    print("Demo completed!")
    print("\nTo start using ScriptMate, run:")
    print("  scriptmate config setup  # Initial configuration")
    print("  scriptmate list files in current directory  # Generate command")
    print("\nFor more examples, see examples/usage_examples.md")


if __name__ == "__main__":
    main()