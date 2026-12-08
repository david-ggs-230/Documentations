.. _git-repository:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
Git Repository Workflow Guide
##################################################################################################

This document covers the full lifecycle of Git repositories: create local repository, create remote repository,
link local and remote, synchronize, branch development, merge, tag, cleanup, clone, archive, and common error handling.
Supports SSH ``git@...`` GitLab remote, runs on Windows cmd.exe, PowerShell and Git Bash (installed / portable Git).

.. contents:: Table of Contents
   :depth: 2
   :local:

**************************************************************************************************
Prerequisites
**************************************************************************************************

==================================================================================================
Environment
==================================================================================================
- Git for Windows (installer or portable ZIP) added to system PATH
- SSH key configured, public key imported to GitLab user profile
- Verify GitLab SSH connectivity:

.. code-block:: bat
    
   ssh -T git@gitlab-server

==================================================================================================
Basic Git Identity Config
==================================================================================================
If you have not set global identity:

.. code-block:: bat
    
   git config --global user.name "Your Full Name"
   git config --global user.email "your.email@example.com"

Recommended baseline settings for Windows:

.. code-block:: bat
    
   git config --global core.autocrlf true
   git config --global init.defaultBranch main
   git config --global pull.rebase false

**************************************************************************************************
Two Main Starting Modes
**************************************************************************************************

==================================================================================================
Mode 1: Start locally (git init), then connect to GitLab remote
==================================================================================================

This workflow covers: create local folder, initialize git repo, add files, commit,
create blank project on GitLab, link remote via SSH, then push the local repo up.

.. note::
  Do **NOT** initialize the GitLab project with README, .gitignore or LICENSE when creating it.
  Leave it completely empty, otherwise you will hit ``refusing to merge unrelated histories``.
  
--------------------------------------------------------------------------------------------------
Step 1: Prepare local folder and initialize repo
--------------------------------------------------------------------------------------------------

.. code-block:: bat
    
   cd /d D:\workspace\demo-project
   git init

Check repository status:

.. code-block:: bat
    
   git status

--------------------------------------------------------------------------------------------------
Step 2: Create repository on GitLab via GUI
--------------------------------------------------------------------------------------------------

1. Open GitLab web page → New project.
2. Choose project name, visibility.
3. Two options on GitLab creation page:
   
   1. **Empty repository (no README, .gitignore, license)** (**Uncheck**: Initialize repository with a README, .gitignore, LICENSE)
   2. **Initialize repository with README / .gitignore / license**

4. Copy the SSH URL: ``git@gitlab-server:group/demo-project.git``

--------------------------------------------------------------------------------------------------
Step 3: Add remote link
--------------------------------------------------------------------------------------------------

.. code-block:: bat
    
   git remote add origin git@gitlab-server:group/demo-project.git

Verify remote:

.. code-block:: bat
    
   git remote -v

If origin already exists and needs replacement:

.. code-block:: bat
    
   git remote remove origin
   git remote add origin git@gitlab-server:group/demo-project.git

--------------------------------------------------------------------------------------------------
Step 4: First sync and push (branch based on remote initialization)
--------------------------------------------------------------------------------------------------

Case A: GitLab remote is empty
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.. code-block:: bat
    
   echo # Demo Project > README.md
   git add .
   git commit -m "initial commit"
   git push -u origin main

Case B: GitLab remote created with initial README
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Remote already has its own root commit. Pull first with unrelated histories flag (one-time only):

.. code-block:: bat
    
   git pull origin main --allow-unrelated-histories
   git push -u origin main

==================================================================================================
Mode 2: Clone existing GitLab remote repository directly
==================================================================================================
This is the most common starting method for existing projects.

.. code-block:: bat
    
   git clone git@gitlab-server:group/demo-project.git

Clone into a custom local folder name:

.. code-block:: bat
    
   git clone git@gitlab-server:group/demo-project.git my-local-folder

After clone, enter the folder, remote ``origin`` and upstream branch are already configured.

.. code-block:: bat
    
   cd demo-project
   git status

**************************************************************************************************
Daily Synchronization Workflow (Pull / Push)
**************************************************************************************************

==================================================================================================
Pull latest changes from remote
==================================================================================================
Before you start editing, always pull latest remote main:

.. code-block:: bat
    
   git pull origin main

If upstream is set, simplified:

.. code-block:: bat
    
   git pull

==================================================================================================
Stage and commit local changes
==================================================================================================
Check modified files:

.. code-block:: bat
    
   git status

Add changed files:

.. code-block:: bat
    
   # add all tracked + new files
   git add .

   # add specific file only
   git add README.md

Commit:

.. code-block:: bat
    
   git commit -m "feat: add new feature description"

==================================================================================================
Push committed changes to remote
==================================================================================================
.. code-block:: bat
    
   git push origin main

Simplified (upstream set):

.. code-block:: bat
    
   git push


--------------------------------------------------------------------------------------------------
git push -u / --set-upstream
--------------------------------------------------------------------------------------------------

``-u`` is shorthand for ``--set-upstream``.
It creates a persistent tracking association between your local branch and a remote upstream branch.
After the first run, you can use bare ``git push`` / ``git pull`` without repeating remote & branch name.

.. code-block:: bash

    git push -u <remote> <branch>
    git push --set-upstream <remote> <branch>

.. code-block:: bash

    # add remote once
    git remote add origin git@gitlab.example.com:group/tutorial-git.git
    # first push & bind upstream
    git push -u origin main

.. code-block:: bash

    # after -u set, subsequent sync
    git push
    git pull

--------------------------------------------------------------------------------------------------
Verify tracking status
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git branch -vv

**************************************************************************************************
Feature Branch Development Lifecycle
**************************************************************************************************

==================================================================================================
Step 1: Sync main branch
==================================================================================================
.. code-block:: bat
    
   git switch main
   git pull origin main

==================================================================================================
Step 2: Create and switch to feature branch
==================================================================================================
.. code-block:: bat
    
   git switch -c feature/login-page

==================================================================================================
Step 3: Develop, commit, push feature branch
==================================================================================================
.. code-block:: bat
    
   git add .
   git commit -m "feat: implement login form"
   git push -u origin feature/login-page

After upstream set for feature branch:

.. code-block:: bat
    
   git push

==================================================================================================
Step 4: Create Merge Request on GitLab
==================================================================================================
Open GitLab web, create Merge Request from ``feature/login-page`` into ``main``.
Review code, check pipeline, resolve discussion comments.

==================================================================================================
Step 5: Merge feature branch into main
==================================================================================================
Option A: Merge on GitLab web UI (recommended for team project)
Option B: Merge locally then push:

.. code-block:: bat
    
   git switch main
   git pull origin main
   git merge --no-ff feature/login-page
   git push origin main

==================================================================================================
Step 6: Clean up after merge
==================================================================================================
Delete local feature branch (safe, only if merged):

.. code-block:: bat
    
   git branch -d feature/login-page

Delete remote feature branch:

.. code-block:: bat
    
   git push origin --delete feature/login-page

Clean stale remote tracking references:

.. code-block:: bat
    
   git fetch --prune

**************************************************************************************************
Tagging (Release Version)
**************************************************************************************************

==================================================================================================
Create lightweight local tag
==================================================================================================
.. code-block:: bat
    
   git tag v1.0.0

==================================================================================================
Create annotated tag (recommended for release)
==================================================================================================
.. code-block:: bat
    
   git tag -a v1.0.0 -m "release v1.0.0"

==================================================================================================
List tags
==================================================================================================
.. code-block:: bat
    
   git tag

==================================================================================================
Push tag to GitLab remote
==================================================================================================
.. code-block:: bat
    
   git push origin v1.0.0

Push all local tags at once:

.. code-block:: bat
    
   git push origin --tags

==================================================================================================
Delete tag
==================================================================================================
Local delete:

.. code-block:: bat
    
   git tag -d v1.0.0

Remote delete:

.. code-block:: bat
    
   git push origin --delete v1.0.0

**************************************************************************************************
Stash: Temporary Save Uncommitted Work
**************************************************************************************************

==================================================================================================
Stash current modified files
==================================================================================================
.. code-block:: bat
    
   git stash save "temp: unfinished login logic"

==================================================================================================
List stash entries
==================================================================================================
.. code-block:: bat
    
   git stash list

==================================================================================================
Recover stash (keep stash record)
==================================================================================================
.. code-block:: bat
    
   git stash apply

==================================================================================================
Recover and remove stash
==================================================================================================
.. code-block:: bat
    
   git stash pop

==================================================================================================
Drop a stash
==================================================================================================
.. code-block:: bat
    
   git stash drop stash@{0}

**************************************************************************************************
View History and Inspect
**************************************************************************************************

==================================================================================================
View commit log
==================================================================================================
.. code-block:: bat
    
   git log --oneline

Graph view (alias recommended):

.. code-block:: bat
    
   git log --oneline --graph --all

==================================================================================================
View diff
==================================================================================================
Compare working directory vs staging:

.. code-block:: bat
    
   git diff

Compare staged vs last commit:

.. code-block:: bat
    
   git diff --staged

==================================================================================================
Show file status
==================================================================================================

.. code-block:: bat
    
   git status

**************************************************************************************************
Rollback and Undo Operations
**************************************************************************************************

==================================================================================================
Undo working directory changes (discard local edit, dangerous)
==================================================================================================
.. code-block:: bat
    
   git checkout -- README.md

==================================================================================================
Unstage file (keep local edits)
==================================================================================================
.. code-block:: bat
    
   git reset HEAD README.md

==================================================================================================
Soft reset: undo last commit, keep changes staged
==================================================================================================
.. code-block:: bat
    
   git reset --soft HEAD~1

==================================================================================================
Hard reset: undo commit and discard all local changes (dangerous)
==================================================================================================
.. code-block:: bat
    
   git reset --hard HEAD~1

.. warning::
   ``--hard`` will permanently delete uncommitted work. Use carefully.

**************************************************************************************************
Archive Repository
**************************************************************************************************
Export snapshot without .git folder:

.. code-block:: bat
    
   git archive --format zip --output release-v1.0.0.zip main

**************************************************************************************************
Common Troubleshooting
**************************************************************************************************

==================================================================================================
fatal: refusing to merge unrelated histories
==================================================================================================
Occurs when local ``git init`` and GitLab GUI created repo both have independent root commits.
This is only needed for the first-time pull:

.. code-block:: bat
    
   git pull origin main --allow-unrelated-histories

==================================================================================================
rejected: non-fast-forward
==================================================================================================
Remote has commits you do not have locally. Pull before push:

.. code-block:: bat
    
   git pull origin main
   git push origin main

==================================================================================================
remote rejected: refusing to delete the current branch
==================================================================================================
Remote bare repository HEAD points to the branch you want to delete.
Enter the bare repository folder and switch remote HEAD first:

.. code-block:: bat
    
   cd /d C:\path\to\bare-repo.git
   git symbolic-ref HEAD refs/heads/main

Then delete remote branch:

.. code-block:: bat
    
   git push origin --delete master

==================================================================================================
Permission denied (publickey)
==================================================================================================
- SSH public key not added to GitLab account
- Wrong private key path
- Test connection: ``ssh -T git@gitlab-server``

==================================================================================================
fatal: remote origin already exists
==================================================================================================
Remove old remote then add new one:

.. code-block:: bat
    
   git remote remove origin
   git remote add origin git@gitlab-server:group/demo-project.git

==================================================================================================
Merge conflict
==================================================================================================

Conflict markers ``<<<<<<<`` / ``=======`` / ``>>>>>>>`` appear in files.

1. Edit files to resolve conflict
2. Add resolved files: ``git add .``
3. Complete merge commit: ``git commit``
4. Abort merge if needed: ``git merge --abort``

==================================================================================================
Rebase conflict
==================================================================================================
1. Resolve conflict files
2. ``git add .``
3. Continue rebase: ``git rebase --continue``
4. Abort rebase: ``git rebase --abort``

.. warning::
   Do not rebase commits that have already been pushed to shared remote branches.

.. seealso::
   - :ref:`git-install`
   - :ref:`git-configuration`
   - :ref:`git-branch`
   - GitLab SSH documentation: https://docs.gitlab.com/ee/user/ssh.html

