import sys
import argparse
import logging
from .agent import TaskAgent

def main():
    parser = argparse.ArgumentParser(description="Secure AI Task Automation Agent")
    parser.add_argument("prompt", type=str, help="Natural language request for the agent")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Simulate actions without executing (default)")
    parser.add_argument("--execute", action="store_false", dest="dry_run", help="Execute approved actions")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()
    
    agent = TaskAgent(dry_run=args.dry_run, verbose=args.verbose)
    
    try:
        agent.run(args.prompt)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
