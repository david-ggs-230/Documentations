.. _git-install:

.. role:: custom-color-primary-bold
   :class: sd-text-primary sd-font-weight-bold

.. rst-class:: title-center h1

##################################################################################################
:custom-color-primary-bold:`Git` Installation Guide for Windows
##################################################################################################

This page describes how to install Git on Windows using either the **official
installer** or the **portable ZIP archive**, and how to configure the environment
so that both ``git.exe`` and ``git-bash.exe`` can be invoked from a standard
Windows ``cmd.exe`` shell.

.. contents:: Table of Contents
   :depth: 3
   :local:

**************************************************************************************************
Scope and Motivation
**************************************************************************************************

Two constraints drive the configuration described here:

1. ``git`` must be available in ``cmd.exe`` (and therefore in
   PowerShell and any third-party tool that shells out to ``cmd``).
2. ``git-bash`` must be launchable from ``cmd.exe`` without leaving the
   current session.

Both are achieved by placing the correct Git directories on the Windows
``PATH`` environment variable.

**************************************************************************************************
Choose an Installation Method
**************************************************************************************************

.. list-table:: Installer vs. Portable ZIP
   :widths: 22 39 39
   :header-rows: 1

   * - Criterion
     - Installer (``.exe``)
     - Portable ZIP (``.zip``)
   * - Administrator rights
     - Required
     - Not required
   * - Registry / system entries
     - Writes uninstall entry, may write system ``PATH``
     - None; fully self-contained
   * - PATH configuration
     - Assisted by the wizard
     - Manual
   * - Per-machine availability
     - Yes (install for all users)
     - Only for the extracted folder's owner
   * - Recommended for
     - Personal workstations, shared build servers
     - Locked-down machines, USB sticks, temporary or CI hosts

Both methods end with the same verification steps
(:ref:`verify-installation`) and the same first-time user configuration
(:ref:`first-time-config`).

**************************************************************************************************
Common Concepts: PATH and Executables
**************************************************************************************************

Git for Windows ships two relevant directories:

.. list-table::
   :widths: 30 70
   :header-rows: 1

   * - Directory
     - Contents of interest
   * - ``<git-root>\cmd``
     - ``git.exe`` — the entry point used by ``cmd.exe`` and third-party tools
   * - ``<git-root>\bin``
     - ``git-bash.exe``, ``bash.exe``, and the MSYS2 core utilities

For the installer, ``<git-root>`` is normally ``C:\Program Files\Git``.
For the portable archive, ``<git-root>`` is the folder you extracted.

.. note::
   
   ``git.exe`` also exists in ``bin``, but adding ``cmd`` to ``PATH`` is
   preferred: it provides the wrapper intended for native Windows shells and
   avoids leaking the full MSYS2 environment into ``cmd.exe``.

**************************************************************************************************
Method A: Official Installer
**************************************************************************************************

==================================================================================================
Download
==================================================================================================

Download the 64-bit standalone installer from the official site:

- https://git-scm.com/download/win

The file name follows the pattern ``Git-<version>-64-bit.exe``.

==================================================================================================
Install Wizard Options
==================================================================================================

The wizard is long; the following options matter for this guide.

**1. Adjusting your PATH environment** — choose
``Git from the command line and also from 3rd-party software``.

This adds ``C:\Program Files\Git\cmd`` to the system ``PATH``, so ``git``
works in ``cmd.exe`` and PowerShell without shadowing Windows built-in tools
(``find.exe``, ``sort.exe``, etc.).

.. warning::
   Selecting ``Use Git from Git Bash only`` leaves ``git`` unavailable in
   ``cmd.exe``. This is the most common cause of the
   ``'git' is not recognized`` error after installation.

**2. Default editor** — pick whichever editor you actually use
(Notepad++, VS Code with ``--wait``, Vim, Nano).

**3. Initial branch name** — ``Let Git decide`` (currently ``master``) or
override to ``main`` for consistency with modern hosting platforms.

**4. HTTPS transport backend** — ``OpenSSL`` for typical corporate
environments; ``Schannel`` only when you must rely on the Windows certificate
store.

**5. Line ending conversions** — ``Checkout Windows-style, commit Unix-style``
(``core.autocrlf=true``) for mixed Windows/Linux teams; ``Checkout as-is``
(``core.autocrlf=false``) if the repository enforces LF via
``.gitattributes``.

**6. Terminal emulator for Git Bash** — ``MinTTY`` (default). Keep the
``Enable experimental support for pseudo consoles`` option **unchecked** if
you run interactive Python or Node REPLs inside Git Bash.

**7. Credential helper** — ``Git Credential Manager`` is the default and
recommended choice for HTTPS remotes.

**8. Extra options** — keep file system caching enabled; enable symbolic
links only if you need them (requires Developer Mode or elevation).

**************************************************************************************************
Method B: Portable ZIP
**************************************************************************************************

==================================================================================================
Download
==================================================================================================

From the same download page, select the **Portable** variant, e.g.
``Git-<version>-64-bit.zip``.

==================================================================================================
Extract
==================================================================================================

1. Extract the archive to a stable, space-free path, for example:

   .. code-block:: text
      
      D:\tools\PortableGit
      
   Avoid ``C:\Program Files`` if you lack administrator rights.

2. Do not move or rename the folder after configuring ``PATH``. Relocating it
   later silently breaks both ``git`` and ``git-bash``.

The archive extracts with ``cmd``, ``bin``, ``mingw64``, ``usr`` and other
subdirectories intact; no installer step is required.

==================================================================================================
Configuring PATH for the Portable Build
==================================================================================================

Add these two directories to ``PATH`` (user scope is sufficient):

.. code-block:: text

   D:\tools\PortableGit\cmd
   D:\tools\PortableGit\bin

GUI procedure:

1. ``Win + R`` → ``sysdm.cpl`` → *Advanced* → *Environment Variables*.
2. Edit ``Path`` under **User variables** (no elevation) or
   **System variables** (requires elevation, applies to all users).
3. Add both entries, confirm each dialog.
4. Close **all** existing ``cmd.exe`` windows and open a new one.

Temporary PATH, for a single ``cmd.exe`` session only:

.. code-block:: bat

   set PATH=D:\tools\PortableGit\cmd;D:\tools\PortableGit\bin;%PATH%

This is the right approach for a USB-stick install or a one-off test; the
change disappears when the window closes.

.. _verify-installation:

**************************************************************************************************
Verify the Installation from cmd.exe
**************************************************************************************************

Open a **new** ``cmd.exe`` window and run:

.. code-block:: bat

   git --version

Expected output (version numbers will differ):

.. code-block:: text

   git version 2.xx.x.windows.1

Confirm the executable being resolved, which distinguishes an installer
build from a portable build:

.. code-block:: bat

   where git

Confirm Git Bash is reachable:

.. code-block:: bat

   git-bash --version

Then launch it inside the current session:

.. code-block:: bat

   git-bash

If ``git-bash`` is not on ``PATH``, invoke it by absolute path — this always
works for both methods:

.. code-block:: bat

   "C:\Program Files\Git\git-bash.exe"

.. note::
   ``git-bash.exe`` lives in the root of ``C:\Program Files\Git`` and its
   launcher copy in ``bin``; the installer's ``PATH`` entry points at ``cmd``,
   so ``git-bash`` on ``PATH`` is only guaranteed when ``bin`` is also added.
   For the portable build both directories are added explicitly, which is why
   the sequence above already covers it.

.. _first-time-config:

**************************************************************************************************
First-Time User Configuration
**************************************************************************************************

Both installation methods read the same global configuration file,
``%USERPROFILE%\.gitconfig``. Run these commands once in ``cmd.exe`` or in
Git Bash:

.. code-block:: bat

   git config --global user.name "Your Full Name"
   git config --global user.email "your.email@example.com"
   git config --global core.autocrlf true
   git config --global init.defaultBranch main
   git config --global core.editor "notepad++"
   
Verify:

.. code-block:: bat

   git config --global --list --show-origin

``--show-origin`` prints the file each setting came from, which is useful when
a portable install and a machine-wide install coexist.

**************************************************************************************************
Smoke Test
**************************************************************************************************

Run in ``cmd.exe``:

.. code-block:: bat

   mkdir test-git
   cd test-git
   git init
   echo # Test > README.md
   git add README.md
   git commit -m "initial commit"
   git log --oneline

If the commit succeeds, user identity and the core plumbing are configured
correctly.

**************************************************************************************************
Using Git Bash from cmd.exe
**************************************************************************************************

==================================================================================================
Launching an interactive shell
==================================================================================================

.. code-block:: bat

   git-bash

Running a single Bash command and returning to ``cmd.exe``:

.. code-block:: bat

   "C:\Program Files\Git\bin\bash.exe" -lc "git status"

The ``-l`` flag starts a login shell so that ``/etc/profile`` and
``~/.bashrc`` are sourced; ``-c`` passes the command. This is the pattern to
use in ``.bat`` scripts, task schedulers, and CI steps that must reuse the
Git Bash environment while staying inside ``cmd.exe``.

Path translation between the two shells:

.. list-table::
   :widths: 40 60
   :header-rows: 1

   * - ``cmd.exe`` path
     - Path inside Git Bash
   * - ``C:\Users\YourName``
     - ``/c/Users/YourName``
   * - ``D:\tools\PortableGit``
     - ``/d/tools/PortableGit``
   * - ``%USERPROFILE%\.gitconfig``
     - ``~/.gitconfig``

.. warning::
   Do not mix separators. In ``cmd.exe`` use ``\`` and ``%VAR%``; inside Git
   Bash use ``/`` and ``$VAR``. Passing a ``cmd``-style path to a Bash
   command usually fails because backslashes are treated as escape characters.

**************************************************************************************************
Troubleshooting
**************************************************************************************************

==================================================================================================
``'git' is not recognized as an internal or external command``
==================================================================================================

- The installer was run with ``Use Git from Git Bash only``; re-run it and
  select the command-line option, or add ``<git-root>\cmd`` manually.
- ``PATH`` was not refreshed — open a new ``cmd.exe``.
- For the portable build, the folder was moved after ``PATH`` was set.
- Diagnose with:

  .. code-block:: bat

     echo %PATH%
     where git
     dir D:\tools\PortableGit\cmd\git.exe

==================================================================================================
``'git-bash' is not recognized``
==================================================================================================

- ``<git-root>\bin`` is missing from ``PATH``; add it.
- Older distributions do not expose ``git-bash`` as a command; use the
  absolute path ``"<git-root>\git-bash.exe"`` instead.

==================================================================================================
Git Bash opens but cannot find a Windows drive
==================================================================================================

Drives are mounted under ``/c``, ``/d`` etc. A drive that was mapped after
Git Bash started is not visible until restart:

.. code-block:: bash

   cd /d/tools/PortableGit
   mount   # list current mounts

==================================================================================================
``fatal: refusing to merge unrelated histories`` when pulling
==================================================================================================

Unrelated to installation, but common right after a first push to a
newly created remote. The local and remote histories share no ancestor.
For a first-time connection where both sides must be preserved:

.. code-block:: bash

   git pull origin-remote main --allow-unrelated-histories

If the local repository is new and its commits are disposable, resetting onto
the remote is cleaner:

.. code-block:: bash

   git fetch origin-remote main
   git reset --hard origin-remote/main

.. warning::
   ``git push --force`` overwrites remote history and discards other people's
   commits. Never use it on a shared branch; prefer
   ``--force-with-lease`` if a rewrite is genuinely required.

**************************************************************************************************
Uninstalling
**************************************************************************************************

- **Installer**: *Settings* → *Apps* → *Git* → *Uninstall*. Check whether a
  ``C:\Program Files\Git`` entry remains in ``PATH`` and remove it manually.
- **Portable ZIP**: delete the extracted folder, then remove its two entries
  from ``PATH``. ``%USERPROFILE%\.gitconfig`` is untouched and shared with any
  other Git installation on the machine.

.. seealso::
   - Official downloads: https://git-scm.com/download/win
   - Git for Windows project: https://git-for-windows.github.io/
   - Pro Git book: https://git-scm.com/book/en/v2
   - Portable Git release notes: https://github.com/git-for-windows/git/releases
