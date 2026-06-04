import subprocess
import sys
import re

def run_command(command_args: list) -> tuple:
    """Run a shell command, stream stdout, and capture stderr."""
    try:
        process = subprocess.Popen(
            command_args,
            stdout=sys.stdout,
            stderr=subprocess.PIPE,
            text=True
        )
        
        stderr_output = process.communicate()[1]
        exit_code = process.returncode
        
        return exit_code, stderr_output
    except FileNotFoundError:
        return 127, f"Command not found: {command_args[0]}\n"
    except Exception as e:
        return 1, f"Execution failed: {str(e)}\n"

def extract_error_query(stderr: str) -> str:
    """Extract a search query from the stderr output."""
    lines = [line.strip() for line in stderr.split('\n') if line.strip()]
    if not lines:
        return ""
    
    # Grab the last line, which usually contains the actual error
    last_line = lines[-1]
    
    # Clean up file paths or specific line numbers
    cleaned = re.sub(r'File ".*?", line \d+', '', last_line)
    cleaned = re.sub(r"'.*?'", '', cleaned)
    return cleaned.strip()
