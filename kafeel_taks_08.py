# ============================================================
#  PART A: SESSION EXERCISES (from the slides)
# ============================================================

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# Right order: check status (C), stage file (B), commit (D), push (A)
ex1_order = "C, B, D, A"

ex1_answer_1 = (
    "It shows an initialized empty/existing Git repository on the current branch "
    "with both files listed as 'Untracked files' (not yet staged or committed)."
)
ex1_answer_2 = (
    "No. A commit saves the snapshot only to your local Git repository; "
    "you must run 'git push' to upload commits to GitHub."
)
ex1_answer_3 = (
    "The dot (.) represents the current directory and stages all new, "
    "modified, and deleted files in the current folder (and subfolders) for commit."
)


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
ex2_error_1 = (
    "Why: Git does not have your name and email configured locally/globally yet. "
    "Fix: git config --global user.name \"Your Name\" and git config --global user.email \"you@example.com\""
)
ex2_error_2 = (
    "Why: There are no commits yet (or the local branch is not named 'main'), so 'main' does not exist to push. "
    "Fix: Make at least one commit first (git add . && git commit -m \"Initial commit\") and run git branch -M main, then git push -u origin main."
)
ex2_error_3 = (
    "Why: The current folder has not been initialized with Git yet (no .git directory). "
    "Fix: git init"
)
ex2_error_4 = (
    "Why: The remote 'main' branch on GitHub has commits not present in your local branch (e.g., created with a README on GitHub). "
    "Fix: git pull --rebase origin main (or git pull origin main), resolve any conflicts, then git push"
)


# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
# Replace with your actual GitHub repository URL after creating it on GitHub
repo_link = "https://github.com/YOUR_GITHUB_USERNAME/bioskillz-codestart-batch-01"


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# Replace with the exact filenames pushed to your GitHub repository
t1_files_in_repo = [
    "yourname_task_01.py",
    "yourname_task_02.py",
    "yourname_task_03.py",
    "yourname_task_04.py",
    "yourname_task_05.py",
    "yourname_task_06.py",
    "yourname_task_07.py",
    "yourname_task_08.py",
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Paste the exact first line (# heading) from your README.md file
t2_readme_title = "# BioSkillz CodeStart — Python Foundations (Batch 01)"


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Paste your actual `git log --oneline` output after making at least 3 commits
t3_git_log = """
a1b2c3d Add Task 08 Git and GitHub solutions
4e5f6g7 Update README with task list and links
8h9i0j1 Add Tasks 01 to 07 solutions
"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Paste the contents of your .gitignore file
t4_gitignore = """
__pycache__/
*.py[cod]
.venv/
venv/
.env
.DS_Store
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# Exact commands used to clone into a new folder, edit a file, and push
t5_commands = """
git clone https://github.com/YOUR_GITHUB_USERNAME/bioskillz-codestart-batch-01.git
cd bioskillz-codestart-batch-01
git add README.md
git commit -m "Update README after clone test"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")