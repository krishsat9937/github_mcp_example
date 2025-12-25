
import subprocess
import json
import os
from django.conf import settings

def mcp_tool(command_args: list[str]) -> dict or list or str or None:
    """
    Executes mcpcurl with the given command arguments and returns the JSON response.
    """
    mcpcurl_path = os.path.join(os.getcwd(), 'mcpcurl')  # Assuming mcpcurl is in the project root
    base_command = [mcpcurl_path, '--stdio-server-cmd',
                    f'/usr/local/bin/github-mcp-server --toolsets repos,issues,pull_requests,code_security stdio']
    full_command = base_command + command_args
    env = {'GITHUB_PERSONAL_ACCESS_TOKEN': settings.GITHUB_PERSONAL_ACCESS_TOKEN}

    print(f"mcp_tool executing command: {full_command}")  # Debug log

    try:
        process = subprocess.Popen(full_command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, env=env, text=True)
        stdout, stderr = process.communicate(timeout=20)
        if stderr:
            print(f"mcpcurl stderr: {stderr}")  # Debug log

        if stdout:
            try:
                return json.loads(stdout)
            except json.JSONDecodeError:
                print(f"mcpcurl stdout is not valid JSON: {stdout}")
                return stdout.strip()
        else:
            return None

    except FileNotFoundError:
        print(f"Error: mcpcurl not found at {mcpcurl_path}")
        return None
    except subprocess.TimeoutExpired:
        print("Error: Timeout communicating with mcpcurl.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while running mcpcurl: {e}")
        return None


# Tool wrapper to make LangChain StructuredTool compatible with CrewAI
from crewai.tools import BaseTool
from langchain.tools import StructuredTool
from pydantic import PrivateAttr
from typing import Type, Any

class StructuredToolWrapper(BaseTool):
    """Wrapper to make LangChain StructuredTool work with CrewAI"""
    
    _structured_tool: StructuredTool = PrivateAttr()
    
    def __init__(self, structured_tool: StructuredTool, **kwargs):
        super().__init__(
            name=structured_tool.name,
            description=structured_tool.description,
            **kwargs
        )
        self._structured_tool = structured_tool
    
    def _run(self, owner: str = "", repo: str = "", path: str = ".", **kwargs) -> str:
        """Run the wrapped StructuredTool"""
        try:
            # For tools that expect specific parameters, construct them properly
            if hasattr(self._structured_tool, 'func'):
                # Get the function signature to understand expected parameters
                func = self._structured_tool.func
                if 'owner' in func.__code__.co_varnames and 'repo' in func.__code__.co_varnames:
                    # This is likely a GitHub tool that needs owner and repo
                    result = func(owner=owner, repo=repo, path=path)
                else:
                    # Pass all available kwargs
                    result = func(**kwargs)
            else:
                # Fallback to run method
                params = {'owner': owner, 'repo': repo, 'path': path}
                result = self._structured_tool.run(params)
            
            return str(result) if result is not None else "No results found"
        except Exception as e:
            return f"Error: {str(e)}"


def wrap_structured_tool(structured_tool: StructuredTool) -> StructuredToolWrapper:
    """Convert a LangChain StructuredTool to CrewAI compatible tool"""
    return StructuredToolWrapper(structured_tool)



# def mcp_tool(command_args: list[str]) -> dict or list or str or None:
#     """
#     Executes mcpcurl with the given command arguments and returns the JSON response.
#     """
#     mcpcurl_path = os.path.join(os.getcwd(), 'mcpcurl')  # Assuming mcpcurl is in the project root
#     base_command = [mcpcurl_path, '--stdio-server-cmd',
#                     f'/usr/local/bin/github-mcp-server --toolsets repos,issues,pull_requests,code_security stdio']
#     full_command = base_command + command_args
#     env = {'GITHUB_PERSONAL_ACCESS_TOKEN': settings.GITHUB_PERSONAL_ACCESS_TOKEN}

#     try:
#         process = subprocess.Popen(full_command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
#                                    stderr=subprocess.PIPE, env=env, text=True)
#         stdout, stderr = process.communicate(timeout=20)
#         if stderr:
#             print(f"mcpcurl error: {stderr}")
#             return None  # Or raise an exception

#         try:
#             return json.loads(stdout)
#         except json.JSONDecodeError:
#             print(f"mcpcurl output is not valid JSON: {stdout}")
#             return stdout.strip()  # Return raw output if not JSON

#     except FileNotFoundError:
#         print(f"Error: mcpcurl not found at {mcpcurl_path}")
#         return None
#     except subprocess.TimeoutExpired:
#         print("Error: Timeout communicating with mcpcurl.")
#         return None
#     except Exception as e:
#         print(f"An unexpected error occurred while running mcpcurl: {e}")
#         return None