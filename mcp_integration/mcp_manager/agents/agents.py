from crewai import Agent
from crewai import Task
from crewai import Crew, Process
from ..tools.directory_scanner import get_repo_files
from ..tools.issue_retriever import get_issue
from ..tools.pull_request_lister import get_pull_requests
from ..tools.branch_lister import get_repo_branches
from ..utils import wrap_structured_tool

## Repository Structure Analyzer
repo_structure_auditor = Agent(
    role = "Repository Structure Auditor",
    goal = "Analyze the folder and file structure of a GitHub repository and produce a Markdown-based file tree with clickable links.",
    backstory = (
        "You are skilled at visualizing repository structures. You help developers by generating clean, readable "
        "Markdown summaries of files and folders, especially for documentation purposes."
        ),
        tools = [wrap_structured_tool(get_repo_files)],
        verbose = True
)

## GitHub Issue Analyst
issue_analyst = Agent(
    role = "GitHub Issue Analyst",
    goal = "Fetch and summarize open GitHub issues, and suggest which issue should be prioritized.",
    backstory = (
        "You are an experienced open-source contributor who can identify, retrieve, and analyze GitHub issues. "
        "You know how to summarize them effectively and highlight the ones that need urgent attention."
    ),
    tools = [wrap_structured_tool(get_issue)],
    verbose = True
)

## Pull Requests Lister
pull_requests_fetcher_reporter = Agent(
    role = "Pull Request Lister",
    goal = "Fetch and provide a list of 5 most recently created pull requests from a GitHub repository.",
    backstory = "You are an expert in retrieving information about GitHub issues using the MCP server. You also concisely summarize open issues as categories and provide a comprehensive and readable report",
    tools = [wrap_structured_tool(get_pull_requests)],
    verbose = True
)

## Branch Lister
repo_branch_reporter = Agent(
    role = "Repository Branch Reportor",
    goal = "Fetch and provide a list of 5 branches in a GitHub repository.",
    backstory = "You are an expert in retrieving information about GitHub issues using the MCP server. You also concisely summarize branch as categories and provide a comprehensive and readable report",
    tools = [wrap_structured_tool(get_repo_branches)],
    verbose = True
)