from git import Repo
import os

def commit_changes(repo_path, message="auto refactor"):
    repo = Repo(repo_path)
    repo.git.add(A=True)
    repo.index.commit(message)
