# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html


# -- Project information --
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "OpenDP Learning"
copyright = "2026, OpenDP Project"
author = "OpenDP Project"
release = "0.1.0"


# -- General configuration --
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinxcontrib.datatemplates',
]
templates_path = ["_templates"]
nitpicky = True
nbsphinx_allow_errors = False


# -- Options for HTML output --
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_logo = "_static/images/opendp-learning-logo.svg"
html_favicon = "favicon.ico"
html_css_files = ["css/custom.css"]
html_theme_options = {
    "github_url": "https://github.com/opendp/learning",
    "announcement": "https://raw.githubusercontent.com/opendp/opendp/refs/heads/main/docs/source/announcement.html",
    "external_links": [
        {"name": "OpenDP Project", "url": "https://opendp.org/"},
        {"name": "OpenDP Library", "url": "https://docs.opendp.org/"},
    ],
}
html_show_sourcelink = False


# -- Options for Myst-Parser --
# https://myst-parser.readthedocs.io/en/latest/syntax/optional.html
