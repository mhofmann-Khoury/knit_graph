Installation
============

Requirements
------------

* Python 3.12 to 3.15 (3.14.1 is excluded because networkx does not support it)
* `networkx <https://networkx.org/>`_ 3.7 or higher (installed automatically)

Install from PyPI
-----------------

.. code-block:: bash

   pip install knit-graphs

Or with Poetry:

.. code-block:: bash

   poetry add knit-graphs

Verify the installation:

.. code-block:: python

   from importlib.metadata import version

   print(version("knit-graphs"))

Development Installation
------------------------

.. code-block:: bash

   git clone https://github.com/mhofmann-Khoury/knit_graph.git
   cd knit_graph
   poetry install --with dev,docs
   poetry run pytest

Building These Docs Locally
---------------------------

The API pages are generated from docstrings and are not stored in git:

.. code-block:: bash

   poetry run sphinx-apidoc -o docs/source/api src/knit_graphs/ --force --module-first --separate --no-toc
   poetry run sphinx-build -b html docs/source/ docs/build/html/

Open ``docs/build/html/index.html`` to view the result.
