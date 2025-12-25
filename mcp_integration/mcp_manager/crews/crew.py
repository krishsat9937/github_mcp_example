from crewai import Crew, Process
from ..tasks.tasks import analyze_repo_structure_task, get_issue_tasks, list_pull_requests_tasks, list_branches_tasks
from ..agents.agents import repo_structure_auditor, issue_analyst, pull_requests_fetcher_reporter, repo_branch_reporter
from ..tools.directory_scanner import get_repo_files
from ..tools.issue_retriever import get_issue

def build_crew(owner: str, repo: str) -> Crew:
    tasks = []
    tasks.extend (analyze_repo_structure_task(owner,repo))

    return Crew(
        agents = [repo_structure_auditor, issue_analyst, pull_requests_fetcher_reporter, repo_branch_reporter],
        tasks = tasks, 
        process = Process.sequential,
        verbose = True,
        cache = True,
    )