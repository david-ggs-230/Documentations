.. _install-sphinx-doc:

.. rst-class:: title-center h1
   
##################################################################################################
Sphinx Doc Environment
##################################################################################################

.. only:: html
   
   .. contents:: Table of Contents
      :depth: 3
      :local:
      
   .. note::
     **Python 3+** is required!


**************************************************************************************************
Manual Install
**************************************************************************************************

==================================================================================================
Create Sphinx-Doc Project
==================================================================================================

#. Create the Sphinx-Doc folder <doc>.
#. Navigate to the <doc> folder.
#. Create and Activate Python virtual environment
    
    .. code-block:: sh
        :linenos:
        
        python -m venv .venv
        # Activate the Python virtual environment - Windows
        .venv\Scripts\activate.bat
        
#. Install Sphinx-Doc packages.
    
    .. code-block:: sh
        :linenos:
        
        # Installing py packages
        pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -U sphinx sphinx_rtd_theme myst-parser sphinx-autobuild sphinx-design
        
    
==================================================================================================
Sphinx-Doc Initialization
==================================================================================================

#. Run sphinx-quickstart <doc-folder>
#. Generate html build
#. Run command: 
    
    .. code-block:: sh
        :linenos:
        
        # interactive
        sphinx-quickstart docs
        # Non-interactive
        sphinx-quickstart --sep --project="<project-name>" --author="<author-name>" -v "<version>" --quiet docs 
        # run html build: 
        #    1. sphinx-build -M html docs/source/ docs/build/
        #       # OR
        #    2. cd docs && make clean && make html
        cd docs
        make clean && make html
        
    
==================================================================================================
Sphinx-Doc Configuration
==================================================================================================

#. Modify the conf.py file
    
    
    .. literalinclude:: include-files/conf.py.txt
       :language: text
       :encoding: utf-8
       :linenos:
       :caption: contents of the conf.py file
       
#. Create custom-theme.css file
    
    .. literalinclude:: include-files/custom-theme.css.txt
       :language: text
       :encoding: utf-8
       :linenos:
       :caption: contents of the _static/css/custom-theme.css file

**************************************************************************************************
Auto Install
**************************************************************************************************
    

1. Run the setup command: 

   .. code-block:: console
      
      # Usage: step01-sphinx-doc-init.bat <docs-folder> <project-name> <author-name> <version>
      step01-sphinx-doc-init.bat Tutorial-SphinxDoc "Tutorial Sphinx Doc" "David G." "1.0.0"
      
2. Create the Doc folder and install the dependencies, update the config.py file and configure the .css file: The step01-sphinx-doc-init.bat file
    
    .. literalinclude:: include-files/step01-sphinx-doc-init.bat.txt
       :language: text
       :encoding: utf-8
       :linenos:
       :caption: contents of the step01-sphinx-doc-init.bat file
    
3. Update the config.py file: The step02-patch-config.py file
    
    .. literalinclude:: include-files/step02-patch-config.py.txt
       :language: text
       :encoding: utf-8
       :linenos:
       :caption: contents of the step02-patch-config.py file
 
4. Configure the custom .css file: The step03-deploy_css.py file
    
    .. literalinclude:: include-files/step03-deploy_css.py.txt
       :language: text
       :encoding: utf-8
       :linenos:
       :caption: contents of the step03-deploy_css.py file
 

**************************************************************************************************
Document Structures
**************************************************************************************************

#. ``###########`` with overline, for parts
#. ``***********`` with overline, for chapters
#. ``===========`` for sections
#. ``-----------`` for subsections
#. ``^^^^^^^^^^^`` for subsubsections
#. ``"""""""""""`` for paragraphs

**************************************************************************************************
Build Command
**************************************************************************************************
    
    .. code-block:: sh
        :linenos:
        
        # Activate .venv
        .venv\Scripts\activate
        # navigate to docs folder
        cd docs
        # clean
        make clean
        # build html
        make html
        # clean and build
        make clean && make html
        