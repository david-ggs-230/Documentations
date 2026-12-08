.. _git-configuration:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
Git Configuration Guide
##################################################################################################

This document covers Git configuration scope, common settings, commands,
and best practices for Windows (both installed Git and portable ZIP Git).
All commands work in ``cmd.exe``, PowerShell, and Git Bash.

.. contents:: Table of Contents
   :depth: 2
   :local:

**************************************************************************************************
Configuration Scope Levels
**************************************************************************************************

Git uses three layered configuration scopes. Settings in lower scope override higher scope.

1. **System (all users on machine)**
   Applies to every user and every repository on this Windows host.
   Requires administrator privileges to modify.

   .. code-block:: bat

      git config --system <key> <value>

   File location:
      
      - Installed Git: ``C:\Program Files\Git\etc\gitconfig``
      - Portable Git: ``<PortableGit>\etc\gitconfig``

2. **Global (user-level, all repos for current Windows user)**
   Most frequently used. Applies to all repositories of the current login user.

   .. code-block:: bat

      git config --global <key> <value>

   File location: 
     
	 ``%USERPROFILE%\.gitconfig`` (e.g. ``C:\Users\John\.gitconfig``)

3. **Local (repository-level)**
   Only valid for the current git repository. Stored inside the repo,
   committed **only if you explicitly add it** (not tracked by default).

   .. code-block:: bat

      git config --local <key> <value>

   File location:
      
	  ``.git\config`` inside the repository folder.

.. note::
   If you omit ``--global`` / ``--system`` / ``--local``, Git defaults to **local**.

**************************************************************************************************
Read and Inspect Config
**************************************************************************************************

==================================================================================================
List config values
==================================================================================================

List all effective config (merged from system → global → local):

.. code-block:: bat

   git config --list

Show which file each config entry comes from:

.. code-block:: bat

   git config --list --show-origin

Inspect a single key:

.. code-block:: bat

   git config user.name

==================================================================================================
Edit config file interactively
==================================================================================================

.. code-block:: bat

   # edit global config
   git config --global --edit

   # edit local repo config
   git config --local --edit

**************************************************************************************************
Basic Identity Settings (Required)
**************************************************************************************************

Set your name and email (used for commit author metadata):

.. code-block:: bat

   git config --global user.name "Your Full Name"
   git config --global user.email "your.email@example.com"

Verify:

.. code-block:: bat

   git config --global user.name
   git config --global user.email

**************************************************************************************************
Line Ending Configuration (Windows Critical)
**************************************************************************************************

Recommended for Windows (works with both installed and portable Git):

.. code-block:: bat

   git config --global core.autocrlf true

- ``true``: Checkout Windows-style (CRLF), commit Unix-style (LF).
  Best for cross-platform projects shared with Linux/macOS.
- ``input``: Checkout as LF, commit as LF. Use if you only work on Windows
  and all teammates also use LF.
- ``false``: Do not convert line endings. Not recommended for mixed OS teams.

==================================================================================================
Optional: set file mode handling
==================================================================================================

.. code-block:: bat

   git config --global core.filemode false

Disables executable permission tracking on Windows (usually desired).

**************************************************************************************************
Default Branch Name
**************************************************************************************************

Set default branch name for newly initialized repositories:

.. code-block:: bat

   git config --global init.defaultBranch main

**************************************************************************************************
Editor Configuration
**************************************************************************************************

Set the default editor used by ``git commit``, ``git rebase -i``, etc.

VS Code example:

.. code-block:: bat

   git config --global core.editor "code --wait"

Notepad++ example:

.. code-block:: bat

   git config --global core.editor "'C:/Program Files/Notepad++/notepad++.exe' -multiInst -notabbar -nosession -noPlugin"

**************************************************************************************************
Remote & Proxy Settings
**************************************************************************************************

==================================================================================================
Remote URL
==================================================================================================

Set remote name and URL (per repository, local scope):

.. code-block:: bat

   git remote add origin-remote git@172.16.20.241:documentations/tutorial-git.git
   git remote set-url origin-remote ssh://172.16.20.241/documentations/tutorial-git.git

==================================================================================================
HTTP proxy
==================================================================================================

HTTP proxy (if behind corporate firewall):

.. code-block:: bat

   git config --global http.proxy http://127.0.0.1:7890
   git config --global https.proxy http://127.0.0.1:7890

Clear proxy:

.. code-block:: bat

   git config --global --unset http.proxy
   git config --global --unset https.proxy

**************************************************************************************************
Pull Behaviour
**************************************************************************************************

Avoid ambiguous merge behaviour when pulling:

.. code-block:: bat

   git config --global pull.rebase false

- ``false`` (default): create merge commit when diverged
- ``true``: rebase your local commits on top of remote
- ``merges``: preserve merge commits while rebasing

**************************************************************************************************
Credential Helper (Windows Credential Manager)
**************************************************************************************************

Store HTTPS credentials in Windows Credential Manager so you do not retype passwords:

.. code-block:: bat

   git config --global credential.helper wincred

For newer Git for Windows versions:

.. code-block:: bat

   git config --global credential.helper manager-core

**************************************************************************************************
Diff & Pager Settings
**************************************************************************************************

Disable pager if you prefer plain output in cmd:

.. code-block:: bat

   git config --global core.pager ""

Colour output (enable coloured log/diff in supporting terminals):

.. code-block:: bat

   git config --global color.ui auto

**************************************************************************************************
Common Useful Aliases
**************************************************************************************************

Add shortcut aliases (global example):

.. code-block:: bat

   git config --global alias.st status
   git config --global alias.co checkout
   git config --global alias.br branch
   git config --global alias.cm "commit -m"
   git config --global alias.lg "log --oneline --graph --all"

After setting:

.. code-block:: bat

   git st
   git cm "feat: add config docs"

**************************************************************************************************
Unset / Delete Configuration Entry
**************************************************************************************************

Syntax:

.. code-block:: bat

   git config --global --unset <key>

Example:

.. code-block:: bat

   git config --global --unset user.email

Remove all entries for one key (rare):

.. code-block:: bat

   git config --global --unset-all http.proxy

**************************************************************************************************
Troubleshooting
**************************************************************************************************

==================================================================================================
Config changes not taking effect
==================================================================================================

- Check scope: confirm you used ``--global`` vs ``--local``
- Run ``git config --list --show-origin`` to see which file provides the active value
- Local repo config overrides global; global overrides system

==================================================================================================
Identity wrong in commits
==================================================================================================

- Commit author is captured **at commit time**. Changing config does not rewrite old commits.
- Use ``git log --pretty=format:"%an <%ae>"`` to inspect author of existing commits.

==================================================================================================
SSH key not picked up
==================================================================================================

SSH identity is handled by OpenSSH / Git Bash ssh-agent, not ``git config``.
Check your ``%USERPROFILE%\.ssh\config``.

.. seealso::
   - :ref:`git-install`
   - Git official config docs: https://git-scm.com/docs/git-config

