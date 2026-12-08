.. _git-ssh-remote:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
Configure Git SSH Remote Push Directory
##################################################################################################

**************************************************************************************************
Configure Git SSH Remote Push Directory
**************************************************************************************************

==================================================================================================
Prerequisites for Git over SSH Remote Push
==================================================================================================

--------------------------------------------------------------------------------------------------
Required items before configuration
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
1. Remote SSH user account
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A valid system user on the remote server is required for SSH login.
This user must have read and write permissions to the target Git repository folder.
Common convention uses a dedicated ``git`` service user.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
2. Bare Git repository on the remote server
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The remote target must be a bare repository created with ``git init --bare``.
Working-tree repositories are not designed to receive direct pushes in normal workflows.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
3. SSH key authentication (recommended)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An SSH public key from the local machine must be added to ``~/.ssh/authorized_keys``
of the remote SSH user. Password-based SSH login works but is not recommended for production.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
4. Network and SSH service accessibility
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The remote server must allow inbound SSH connections.
If a non-default port is used, the port number must be specified in the SSH URL or local SSH config.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
5. Correct filesystem permissions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The repository directory and internal Git files must be owned by the remote SSH user.
Overly open world-readable permissions may break SSH key checks or introduce security risks.

==================================================================================================
Two common SSH URL formats
==================================================================================================

--------------------------------------------------------------------------------------------------
SCP-style (simple, default port 22)
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   user@server-ip:/path/to/repository.git

Example:

.. code-block:: bash

   git@172.16.20.241:documentations/tutorial-git.git

--------------------------------------------------------------------------------------------------
Standard ssh:// format (required for custom SSH ports)
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   ssh://user@server-ip:port/path/to/repository.git

Example with port ``2222``:

.. code-block:: bash

   ssh://git@172.16.20.241:2222/home/git/documentations/tutorial-git.git

==================================================================================================
Remote management commands
==================================================================================================

--------------------------------------------------------------------------------------------------
Add a new remote
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Basic command
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git remote add origin-remote git@172.16.20.241:documentations/tutorial-git.git

--------------------------------------------------------------------------------------------------
Update an existing remote URL
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Change fetch and push URL together
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git remote set-url origin-remote git@172.16.20.241:documentations/tutorial-git.git

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Set separate push-only URL (optional)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git config remote.origin-remote.pushurl git@172.16.20.241:documentations/tutorial-git.git

--------------------------------------------------------------------------------------------------
Verify the remote configuration
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git remote -v

Sample output:

.. code-block:: text

   origin-remote  git@172.16.20.241:documentations/tutorial-git.git (fetch)
   origin-remote  git@172.16.20.241:documentations/tutorial-git.git (push)

==================================================================================================
Server-side preparation
==================================================================================================

--------------------------------------------------------------------------------------------------
Create a bare Git repository
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   su - git
   mkdir -p documentations
   cd documentations
   git init --bare tutorial-git.git

--------------------------------------------------------------------------------------------------
Set proper ownership and permissions
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   chown -R git:git /home/git/documentations
   chmod -R go-rwx /home/git/documentations

==================================================================================================
SSH authentication notes
==================================================================================================

--------------------------------------------------------------------------------------------------
Identity clarification
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Key distinction: SSH system user vs commit identity
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
Authentication rules
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

- Git over SSH authenticates as the server system user, not your commit author.
- Commit name and email are local Git settings:

.. code-block:: bash

   git config user.name "Your Name"
   git config user.email "your.email@example.com"

- Prefer SSH public-key authentication; avoid password login in production.
- Use ``~/.ssh/config`` for custom private keys or host aliases.

==================================================================================================
Test connection and push
==================================================================================================

.. code-block:: bash

   ssh git@172.16.20.241
   git push -u origin-remote main

**************************************************************************************************
GitHub SSH Push
**************************************************************************************************

==================================================================================================
Prerequisites for GitHub SSH Push
==================================================================================================

--------------------------------------------------------------------------------------------------
Required items before configuration
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
1. GitHub account and repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You need an active GitHub account and an existing GitHub repository.
The repository can be created via the GitHub web interface.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
2. SSH key pair on your local machine
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Generate an SSH key pair locally if you do not have one.
The public key must be added to your GitHub account SSH settings.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
3. SSH service and network access
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Outbound SSH access to ``github.com`` (port 22) must be allowed.
If port 22 is blocked, GitHub provides an SSH alternative on port 443.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
4. Correct repository SSH URL
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Copy the official SSH URL from your GitHub repository page.
The standard format is ``git@github.com:OWNER/REPOSITORY.git``.

==================================================================================================
Generate and register SSH key
==================================================================================================

--------------------------------------------------------------------------------------------------
Create an Ed25519 SSH key (recommended)
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   ssh-keygen -t ed25519 -C "your-email@example.com"

Follow the prompt; you may set a passphrase for extra security.

--------------------------------------------------------------------------------------------------
Add the public key to GitHub
--------------------------------------------------------------------------------------------------

1. Print your public key:

.. code-block:: bash

   cat ~/.ssh/id_ed25519.pub

2. Copy the full output.
3. Open GitHub → Settings → SSH and GPG keys → New SSH key.
4. Paste the public key and save.

--------------------------------------------------------------------------------------------------
Test GitHub SSH connectivity
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   ssh -T git@github.com

A successful message confirms authentication works.

==================================================================================================
Set GitHub remote with SSH
==================================================================================================

--------------------------------------------------------------------------------------------------
Add a new SSH remote
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git remote add origin git@github.com:OWNER/REPOSITORY.git

--------------------------------------------------------------------------------------------------
Switch existing remote from HTTPS to SSH
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git remote set-url origin git@github.com:OWNER/REPOSITORY.git

--------------------------------------------------------------------------------------------------
Verify the remote
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git remote -v

==================================================================================================
Push to GitHub over SSH
==================================================================================================

--------------------------------------------------------------------------------------------------
First push (set upstream)
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git push -u origin main

--------------------------------------------------------------------------------------------------
Subsequent pushes
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git push

==================================================================================================
Port 22 blocked workaround
==================================================================================================

--------------------------------------------------------------------------------------------------
SSH over HTTPS port 443
--------------------------------------------------------------------------------------------------

Add this block to your local ``~/.ssh/config``:

.. code-block:: text

   Host github.com
     Hostname ssh.github.com
     Port 443
     User git

Test again:

.. code-block:: bash

   ssh -T git@github.com

==================================================================================================
Important notes
==================================================================================================

--------------------------------------------------------------------------------------------------
Identity clarification
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Git commit identity vs SSH login identity
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
Distinction
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

- The SSH user for GitHub is always ``git``, not your GitHub username.
- Your commit ``user.name`` / ``user.email`` controls the author record, separate from SSH authentication.
- A passphrase-protected SSH key requires an SSH agent or key manager.

**************************************************************************************************
Upload One Git Repository into a Subdirectory of Another GitHub Repository
**************************************************************************************************

==================================================================================================
Critical Limitation: GitHub Remote URL Does Not Accept Subdirectory Paths
==================================================================================================

GitHub SSH remote addresses only point to the repository root.
**You cannot use**:
``git@github.com:david-ggs-230/Documentations/tutorial-git.git``

GitHub parses the segment after ``:`` strictly as ``<owner>/<repository>``.
Subdirectories live **inside repository content**, not inside the remote URL.
This rule caused your earlier ``not a valid repository name`` error.

==================================================================================================
Three Available Workflows
==================================================================================================

--------------------------------------------------------------------------------------------------
Approach 1: Plain static subdirectory (no separate Git history)
--------------------------------------------------------------------------------------------------

Use this if you only want to copy files into a folder, without maintaining an independent child repository.
The folder ``tutorial-git`` becomes a normal directory inside your parent ``Documentations`` repo.

.. code-block:: bash

   # Copy all child files into ./tutorial-git
   mkdir -p tutorial-git
   cp -r /path/to/tutorial-git-source/* tutorial-git/

   git add ./tutorial-git
   git commit -m "Add tutorial-git content as static subdirectory"
   git push origin-github main

Pros: simplest workflow, no special git commands.
Cons: no separate version history for the child project.

--------------------------------------------------------------------------------------------------
Approach 2: Git Submodule — lightweight link to an independent repository
--------------------------------------------------------------------------------------------------

A submodule stores only a pointer (commit hash) to the child repository.
The child repo remains fully independent.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Add the submodule
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git submodule add git@github.com:david-ggs-230/Tutorial-git.git tutorial-git
   git add .gitmodules tutorial-git
   git commit -m "Add Tutorial-git as submodule under tutorial-git/"
   git push origin-github main

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Clone and synchronise submodules later
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   # Full clone including submodule content
   git clone --recurse-submodules git@github.com:david-ggs-230/Documentations.git

   # Pull latest commits from child remote
   git submodule update --remote tutorial-git

Pros: clean separation, small parent repo, fixed pinned commit version.
Cons: every collaborator must use ``--recurse-submodules`` or run init commands; CI needs extra steps.

--------------------------------------------------------------------------------------------------
Approach 3: Git Subtree — embed child repository fully inside parent
--------------------------------------------------------------------------------------------------

Subtree imports all files (and optionally squashed history) of the child repo directly into your parent repository.
After import, ``tutorial-git/`` behaves like a normal folder for regular ``git pull / push``.

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Add subtree (recommended with --squash)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git subtree add --prefix=tutorial-git git@github.com:david-ggs-230/Tutorial-git.git main --squash
   git push origin-github main

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Pull new updates from the child repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git subtree pull --prefix=tutorial-git git@github.com:david-ggs-230/Tutorial-git.git main --squash

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Push local subtree changes back to the child repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git subtree push --prefix=tutorial-git git@github.com:david-ggs-230/Tutorial-git.git main

Pros: normal ``git clone`` fetches everything automatically, easy for documentation repos.
Cons: parent repository size grows; subtree push/pull syntax is non-standard.

==================================================================================================
Comparison: Submodule vs Subtree
==================================================================================================

+--------------------------+---------------------------------+----------------------------------+
| Feature                  | Git Submodule                   | Git Subtree                      |
+==========================+=================================+==================================+
| Child repo history       | Fully separate                  | Merged / squashed into parent    |
+--------------------------+---------------------------------+----------------------------------+
| Normal clone behaviour   | Missing submodule by default    | Contains all files immediately   |
+--------------------------+---------------------------------+----------------------------------+
| Parent repo storage size | Small (only commit pointer)     | Larger (full child content)      |
+--------------------------+---------------------------------+----------------------------------+
| Best fit                 | Independent reusable components | Documentation, static content    |
+--------------------------+---------------------------------+----------------------------------+

==================================================================================================
Troubleshooting
==================================================================================================

--------------------------------------------------------------------------------------------------
Rejected push: fetch first
--------------------------------------------------------------------------------------------------

This appears when the GitHub remote branch already contains commits not present locally.
Run this before pushing, for unrelated initial histories:

.. code-block:: bash

   git pull origin-github main --allow-unrelated-histories

**************************************************************************************************
Git Subtree for GitHub Repository (Examples)
**************************************************************************************************

==================================================================================================
Overview
==================================================================================================

``git subtree`` embeds a separate Git repository as a normal subdirectory inside your parent repository.
For this example:

* Parent repository: ``git@github.com:david-ggs-230/Documentations.git``
* Child repository: ``git@github.com:david-ggs-230/tutorial-git.git``
* Target subdirectory inside parent: ``tutorial-git/``

Compared with ``git submodule``:

* Subtree stores the actual child files inside the parent; a regular clone gets all content.
* Submodule only stores a pointer; child content must be fetched separately.

==================================================================================================
Prerequisites
==================================================================================================

--------------------------------------------------------------------------------------------------
Before starting
--------------------------------------------------------------------------------------------------

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Requirements
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Git version supporting ``git subtree`` (included in most modern Git distributions).
- SSH access configured for both GitHub repositories.
- No existing folder named ``tutorial-git`` inside the parent repository.
- Confirm the default branch name of the child repository (``main`` or ``master``).

==================================================================================================
Add the child repository as a subtree
==================================================================================================

--------------------------------------------------------------------------------------------------
Run subtree add
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   # Enter the parent repository
   cd Documentations

   # Embed tutorial-git into ./tutorial-git
   git subtree add --prefix=tutorial-git git@github.com:david-ggs-230/tutorial-git.git main --squash

``--prefix=tutorial-git``
   The directory name inside the parent repository.

``--squash``
   Combines the entire child repository history into one single commit in the parent,
   keeping the parent commit log clean for documentation collections.

--------------------------------------------------------------------------------------------------
Push the parent repository
--------------------------------------------------------------------------------------------------

.. code-block:: bash

   git add .
   git commit -m "Add tutorial-git as git subtree"
   git push origin-github main

==================================================================================================
Pull latest updates from the child repository
==================================================================================================

When the upstream ``tutorial-git`` repository receives new changes:

.. code-block:: bash

   git subtree pull --prefix=tutorial-git git@github.com:david-ggs-230/tutorial-git.git main --squash
   git push origin-github main

==================================================================================================
Push local subtree changes back to the child repository
==================================================================================================

If you modify files inside ``tutorial-git/`` and want to publish those changes
to the original ``tutorial-git`` GitHub repository:

.. code-block:: bash

   git subtree push --prefix=tutorial-git git@github.com:david-ggs-230/tutorial-git.git main

==================================================================================================
Troubleshooting
==================================================================================================

--------------------------------------------------------------------------------------------------
could not find remote ref main
--------------------------------------------------------------------------------------------------

The child repository may use ``master`` or another default branch.
Inspect remote branch names:

.. code-block:: bash

   git ls-remote git@github.com:david-ggs-230/tutorial-git.git

Replace ``main`` with the correct branch name in your subtree command.

--------------------------------------------------------------------------------------------------
Prefix already exists
--------------------------------------------------------------------------------------------------

Delete or rename the existing ``tutorial-git`` folder before ``git subtree add``.

--------------------------------------------------------------------------------------------------
Merge conflict / unrelated histories
--------------------------------------------------------------------------------------------------

``--squash`` usually avoids unrelated-history conflicts.
If a pull still fails, verify that the child branch is valid and reachable.

==================================================================================================
Subtree vs Submodule Quick Reference
==================================================================================================

+--------------------------+----------------------------------+-----------------------------------+
| Feature                  | Git Subtree                      | Git Submodule                     |
+==========================+==================================+===================================+
| Child file content       | Stored inside parent             | Not stored, only a commit pointer |
+--------------------------+----------------------------------+-----------------------------------+
| Normal ``git clone``     | Gets everything automatically    | Requires extra init/update steps  |
+--------------------------+----------------------------------+-----------------------------------+
| Parent repository size   | Larger                           | Smaller                           |
+--------------------------+----------------------------------+-----------------------------------+
| Best use case            | Documentation, bundled content   | Independent reusable components   |
+--------------------------+----------------------------------+-----------------------------------+


.. warning::
   Do not rebase commits that have already been pushed to shared remote branches.

.. seealso::
   - :ref:`git-install`
   - :ref:`git-configuration`
   - :ref:`git-branch`
   - :ref:`git-rebase`
   - GitLab SSH documentation: https://docs.gitlab.com/ee/user/ssh.html

