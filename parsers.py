import argparse

parser = argparse.ArgumentParser(description="practice-agent-v2")
parser.add_argument("user_prompt", type=str, help="User prompt for the AI agent")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()