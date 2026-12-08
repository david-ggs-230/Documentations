.. _git-branch:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
Git Branch Workflow Guide
##################################################################################################

This document covers common Git branch operations: create, list, switch, rename, merge, delete,
and troubleshooting. Commands are compatible with Windows (installed / portable Git),
runnable in cmd.exe, PowerShell and Git Bash.

.. contents:: Table of Contents
   :depth: 2
   :local:

**************************************************************************************************
List Branches
**************************************************************************************************

==================================================================================================
Show local branches
==================================================================================================

.. code-block:: bat

   git branch

The current active branch will be marked with ``*``.

==================================================================================================
Show local + remote branches
==================================================================================================

.. code-block:: bat

   git branch -a

==================================================================================================
Show only remote branches
==================================================================================================

.. code-block:: bat

   git branch -r

==================================================================================================
Show branches with last commit
==================================================================================================

.. code-block:: bat

   git branch -v

**************************************************************************************************
Create New Branch
**************************************************************************************************

==================================================================================================
Create branch (stay on current branch)
==================================================================================================

.. code-block:: bat

   git branch feature/demo

This creates a new branch pointer at your current HEAD, **does not switch into it**.

==================================================================================================
Create and switch to new branch (recommended)
==================================================================================================

.. code-block:: bat

   git switch -c feature/demo

Older equivalent (still widely used):

.. code-block:: bat

   git checkout -b feature/demo

==================================================================================================
Create branch from a specific commit / tag / other branch
==================================================================================================

.. code-block:: bat

   git switch -c hotfix/issue-123 7a2bc91
   git switch -c hotfix/issue-123 main

**************************************************************************************************
Switch Between Branches
**************************************************************************************************

==================================================================================================
Switch to an existing branch
==================================================================================================

.. code-block:: bat

   git switch main

Legacy checkout syntax:

.. code-block:: bat

   git checkout main

.. warning::
   Uncommitted modified files will be carried over to the target branch if there is no conflict.
   Commit or stash changes before switching to avoid unexpected behaviour.

==================================================================================================
Quick switch back to previous branch
==================================================================================================

.. code-block:: bat

   git switch -

**************************************************************************************************
Rename Branch
**************************************************************************************************

==================================================================================================
Rename current local branch
==================================================================================================

.. code-block:: bat

   git branch -m new-branch-name

==================================================================================================
Rename a different local branch
==================================================================================================

.. code-block:: bat

   git branch -m old-name new-name

==================================================================================================
Push renamed branch and clean old remote name
==================================================================================================

.. code-block:: bat

   git push origin-remote new-branch-name
   git push origin-remote --delete old-name

**************************************************************************************************
Merge Branches
**************************************************************************************************

==================================================================================================
Basic merge workflow
==================================================================================================

1. Switch to the target branch (usually ``main``):

.. code-block:: bat

   git switch main

2. Pull latest remote changes:

.. code-block:: bat

   git pull origin-remote main

3. Merge your feature branch into main:

.. code-block:: bat

   git merge feature/demo

==================================================================================================
Merge with --no-ff (force merge commit, preserve branch history)
==================================================================================================

.. code-block:: bat

   git merge --no-ff feature/demo

Use this when you want to clearly mark where a feature branch was merged.

==================================================================================================
Resolve merge conflicts
==================================================================================================

When conflict appears, Git will stop merging.
Conflict markers ``<<<<<<<`` / ``=======`` / ``>>>>>>>`` are inserted in files.

Steps:
1. Edit files to resolve conflicts
2. Stage resolved files

.. code-block:: bat

   git add .

3. Complete merge commit

.. code-block:: bat

   git commit

==================================================================================================
Abort merge (cancel merge operation)
==================================================================================================

.. code-block:: bat

   git merge --abort

Legacy equivalent:

.. code-block:: bat

   git reset --merge

**************************************************************************************************
Delete Branches
**************************************************************************************************

==================================================================================================
Delete local branch (safe, only if merged)
==================================================================================================

.. code-block:: bat

   git branch -d feature/demo

==================================================================================================
Force delete local branch (unmerged changes will be lost)
==================================================================================================

.. code-block:: bat

   git branch -D feature/demo

==================================================================================================
Delete remote branch
==================================================================================================

.. code-block:: bat

   git push origin-remote --delete feature/demo

**************************************************************************************************
Track Remote Branches
**************************************************************************************************

==================================================================================================
Set upstream when pushing new branch
==================================================================================================

.. code-block:: bat

   git push -u origin-remote feature/demo

After setting upstream, later push / pull can be simplified:

.. code-block:: bat

   git push
   git pull

==================================================================================================
Change upstream tracking branch
==================================================================================================

.. code-block:: bat

   git branch --set-upstream-to=origin-remote/main main

==================================================================================================
Remove stale remote tracking references
==================================================================================================

.. code-block:: bat

   git fetch --prune

**************************************************************************************************
Rebase (alternative to merge)
**************************************************************************************************

.. note::
   Rebase rewrites commit history. **Do not rebase public/shared branches.**

==================================================================================================
Rebase feature branch onto main
==================================================================================================

1. Switch to feature branch:

.. code-block:: bat

   git switch feature/demo

2. Rebase:

.. code-block:: bat

   git rebase main

If conflict occurs during rebase:
- Resolve file conflicts
- ``git add .``
- Continue rebase:

.. code-block:: bat

   git rebase --continue

Abort rebase:

.. code-block:: bat

   git rebase --abort


**************************************************************************************************
Typical Feature Branch Workflow
**************************************************************************************************

==================================================================================================
Step 1: Sync main
==================================================================================================
.. code-block:: bat

   git switch main
   git pull origin-remote main

==================================================================================================
Step 2: Create feature branch
==================================================================================================
.. code-block:: bat

   git switch -c feature/my-new-feature

==================================================================================================
Step 3: Commit changes
==================================================================================================
.. code-block:: bat

   git add .
   git commit -m "feat: implement new feature"

==================================================================================================
Step 4: Push and set upstream
==================================================================================================
.. code-block:: bat

   git push -u origin-remote feature/my-new-feature

==================================================================================================
Step 5: After review, merge into main
==================================================================================================
.. code-block:: bat

   git switch main
   git pull origin-remote main
   git merge --no-ff feature/my-new-feature
   git push origin-remote main

==================================================================================================
Step 6: Clean up
==================================================================================================
.. code-block:: bat

   git branch -d feature/my-new-feature
   git push origin-remote --delete feature/my-new-feature

**************************************************************************************************
Troubleshooting
**************************************************************************************************

==================================================================================================
error: cannot switch branch: you have uncommitted changes
==================================================================================================
Option 1: commit

.. code-block:: bat
   
   git commit -m "save work"

Option 2: stash temporarily

.. code-block:: bat
   
   git stash
   git switch main
   git stash pop

==================================================================================================
non-fast-forward when pushing branch
==================================================================================================
Remote branch has new commits. Pull or rebase first:

.. code-block:: bat
   
   git pull --rebase origin-remote feature/demo

==================================================================================================
refusing to merge unrelated histories
==================================================================================================
You saw this error earlier. Use only for initial repository joining:

.. code-block:: bat
   
   git pull origin-remote main --allow-unrelated-histories

==================================================================================================
Branch not shown after remote delete
==================================================================================================

Run prune to clean stale remote tracking entries:

.. code-block:: bat
   
   git fetch --prune

==================================================================================================
remote rejected: refusing to delete the current branch (local bare repository)
==================================================================================================

Message: ``refusing to delete the current branch: refs/heads/master``

--------------------------------------------------------------------------------------------------
Reason
--------------------------------------------------------------------------------------------------

The command ``git symbolic-ref refs/remotes/<remote>/HEAD`` only updates your local tracking metadata, **it does NOT change the HEAD inside the bare remote repository**.
The bare repository itself still has HEAD pointing to master, Git blocks deletion for safety.

--------------------------------------------------------------------------------------------------
Solution for local disk bare repo
--------------------------------------------------------------------------------------------------

1. Navigate into the bare repository folder on disk:

.. code-block:: bat
   
   cd /d <the local disk bare repository folder>

2. Update the bare repository HEAD to main:

.. code-block:: bat
   
   git symbolic-ref HEAD refs/heads/main

3. Return to your working repository and delete the remote branch:

.. code-block:: bat
   
   cd /d <the local disk working repository folder>
   git push origin-local --delete master

4. Clean stale remote tracking references:

.. code-block:: bat
   
   git fetch --prune origin-local

--------------------------------------------------------------------------------------------------
Warning
--------------------------------------------------------------------------------------------------

Setting ``receive.denyDeleteCurrent=ignore`` bypasses this protection, use only for private local bare repositories.

   
   
.. seealso::
   - :ref:`git-install`
   - :ref:`git-configuration`
   - Git official branch docs: https://git-scm.com/docs/git-branch
