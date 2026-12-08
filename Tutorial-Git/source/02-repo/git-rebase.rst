.. _git-rebase:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
Git Rebase
##################################################################################################
**************************************************************************************************
Overview
**************************************************************************************************
``git rebase`` rewrites commit history. It replays commits from your current branch on top of another base branch.
It produces a linear commit graph, different from ``git merge`` which creates merge commits.

.. warning::
  
  - **Never rebase commits that have already been pushed to shared remote branches.**
  - Rebasing rewrites commit hashes and will break collaborators' local copies.
  - Safe rule: only rebase local, unpushed commits.

==================================================================================================
Basic Concept
==================================================================================================
- Merge: keeps original history, adds a new merge commit.
- Rebase: moves your branch base, replays your commits one by one onto the target branch, linear history.

--------------------------------------------------------------------------------------------------
Syntax
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git rebase <base-branch>

==================================================================================================
Common Workflow: Rebase feature branch onto main
==================================================================================================
--------------------------------------------------------------------------------------------------
Step 1: Switch to your feature branch
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git checkout feature/login-page
    # or
    git switch feature/login-page

--------------------------------------------------------------------------------------------------
Step 2: Fetch latest remote changes
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git fetch origin

--------------------------------------------------------------------------------------------------
Step 3: Rebase on top of origin/main
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git rebase origin/main

--------------------------------------------------------------------------------------------------
Step 4: Handle conflicts during rebase
--------------------------------------------------------------------------------------------------
When conflict appears, git pauses rebase:

.. code-block:: bash

    # edit conflicted files, resolve <<<<<<< markers
    git add <resolved-files>

    # continue rebase after resolution
    git rebase --continue

    # abort entire rebase and restore original state if needed
    git rebase --abort

==================================================================================================
Interactive Rebase (edit, squash, reorder commits)
==================================================================================================
.. code-block:: bash

    # rebase last N commits interactively, example last 3 commits
    git rebase -i HEAD~3

Editor opens with commit list:

.. code-block::

    pick abc123 first commit message
    pick def456 second commit message
    pick ghi789 third commit message

Available commands:
  - ``pick``: keep commit as-is
  - ``reword``: change commit message only
  - ``edit``: pause rebase to modify commit content
  - ``squash``: combine this commit into previous one, combine messages
  - ``fixup``: combine into previous one, discard this commit's message
  - ``drop``: delete this commit
  
.. note::
  After save and close editor, git applies your interactive rebase plan.

==================================================================================================
Rebase vs Merge Comparison
==================================================================================================
--------------------------------------------------------------------------------------------------
git merge
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git checkout feature
    git merge main
	
- Preserves full history
- Creates merge commit
- Safe for shared branches
- Graph has forks and merge nodes

--------------------------------------------------------------------------------------------------
git rebase
--------------------------------------------------------------------------------------------------
.. code-block:: bash

    git checkout feature
    git rebase main
	
- Rewrites commit history
- No extra merge commit
- Linear, clean log
- UNSAFE on pushed shared branches

==================================================================================================
Push after successful local rebase (force push, use carefully)
==================================================================================================
.. warning::
  Force push overwrites remote branch. Only use this on your own private feature branch.

.. code-block:: bash

    git push --force-with-lease origin feature/login-page

Prefer ``--force-with-lease`` over plain ``--force``, it checks remote has no new commits you have not fetched yet.

==================================================================================================
Troubleshooting
==================================================================================================
--------------------------------------------------------------------------------------------------
Case 1: accidentally rebased pushed shared branch
--------------------------------------------------------------------------------------------------
Stop force push. Notify team, or revert to merge workflow.

--------------------------------------------------------------------------------------------------
Case 2: stuck in rebase mode
--------------------------------------------------------------------------------------------------
Check status:
.. code-block:: bash

    git status

If you do not want to proceed:
.. code-block:: bash

    git rebase --abort

--------------------------------------------------------------------------------------------------
Case 3: rebase reports nothing to do
--------------------------------------------------------------------------------------------------
Your current branch is already up-to-date with the target base branch, no commits to replay.

.. warning::
   Do not rebase commits that have already been pushed to shared remote branches.

.. seealso::
   - :ref:`git-install`
   - :ref:`git-configuration`
   - :ref:`git-branch`
   - GitLab SSH documentation: https://docs.gitlab.com/ee/user/ssh.html

