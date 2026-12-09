knit-graphs
===========

A graph representation of knitted structures where each loop is a node and edges represent yarn and stitch relationships.

.. image:: https://img.shields.io/pypi/v/knit-graphs
   :target: https://pypi.org/project/knit-graphs/
   :alt: PyPI Version

.. image:: https://img.shields.io/pypi/pyversions/knit-graphs
   :target: https://pypi.org/project/knit-graphs/
   :alt: Python Versions

Quick Start
-----------

Install from PyPI (requires Python 3.12 or higher, see :doc:`installation`):

.. code-block:: bash

   pip install knit-graphs

Generate a knit-purl ribbed swatch:

.. code-block:: python

   from knit_graphs.basic_knit_graph_generators import kp_rib_swatch

   swatch = kp_rib_swatch(10, 10)

Where to Start in the API
-------------------------

* :mod:`knit_graphs.Knit_Graph`: the main data structure, a graph of loops connected by yarn and stitch edges.
* :mod:`knit_graphs.Loop` and :mod:`knit_graphs.Yarn`: the nodes of the graph and the yarns that connect them.
* :mod:`knit_graphs.Course`: rows of loops in the knit graph.
* :mod:`knit_graphs.artin_wale_braids`: wales and the Artin braid representation of wale crossings.
* :mod:`knit_graphs.basic_knit_graph_generators`: ready-made swatches and tubes that double as examples for building graphs.
* :mod:`knit_graphs.Knit_Graph_Visualizer`: simple visualization for debugging knit graphs.

Documentation
-------------

.. toctree::
   :maxdepth: 2

   installation
   api/knit_graphs

Links
-----

* `Source code <https://github.com/mhofmann-Khoury/knit_graph>`_
* `Issue tracker <https://github.com/mhofmann-Khoury/knit_graph/issues>`_
* `PyPI package <https://pypi.org/project/knit-graphs/>`_

The knit graph design comes from `KnitPicking Texture <https://doi.org/10.1145/3332165.3347886>`_.
This project is licensed under the MIT License.

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
