#!/usr/bin/env python3
"""
ScriptMate Demo Script
Demonstrates complete configuration and usage workflow
"""

import json
from pathlib import Path

def create_demo_config():
    """Create demo configuration"""
    config_dir = Path.home() / '.scriptmate'
    config_dir.mkdir(exist_ok=True)
    
    demo_config = {
        "api_key": "demo-api-key-12345",
        "model_name": "gpt-3.5-turbo",
        "base_url": "https://api.openai.com/v1",
        "temperature": 0.1,
        "max_tokens": 1000
    }
    
    config_file = config_dir / 'config.json'
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(demo_config, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Demo configuration created: {config_file}")
    return config_file

def show_demo_usage():
    """Show usage examples"""
    print("\n🚀 ScriptMate Usage Demo:")
    print("=" * 50)
    
    examples = [
        "scriptmate generate list files in current directory",
        "scriptmate generate find all Python files",
        "scriptmate generate show system memory usage",
        "scriptmate generate create a new directory called test",
        "scriptmate generate --dry-run delete temporary files"
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example}")
    
    print("\n📚 More commands:")
    print("- scriptmate info          # Show system information")
    print("- scriptmate config show   # Show configuration")
    print("- scriptmate config test   # Test configuration")
    print("- scriptmate history       # View history")

if __name__ == '__main__':
    print("🎯 ScriptMate Demo Setup")
    print("=" * 30)
    
    # Create demo configuration
    # config_file = create_demo_config()
    # print(f"\n💡 Tip: Configuration file located at {config_file}")
    
    # Show usage examples
    show_demo_usage()
    
    print("Now you can use ScriptMate commands!")