#! /usr/bin/env python3

import os
import sys

#
# Memorandum:
#
# Install from sources (developer):
#     git clone https://github.com/srio/OASYS2-PHOTOLAB
#     cd OASYS2-PHOTOLAB
#     python -m pip install -e . --no-deps --no-build-isolation
#
# Upload to pypi (when uploading, increment the version number):
#     rm -fR dist
#     python setup.py sdist
#     python -m twine upload dist/*
#
# Install from pypi:
#     python -m pip install OASYS2-PHOTOLAB
#

from setuptools import find_packages, setup

NAME = 'OASYS2-PHOTOLAB'

VERSION = '0.0.4'
ISRELEASED = False

DESCRIPTION = 'WIDGETS DEVELOPED BY M. SANCHEZ DEL RIO FOR PROCESSING PHOTOGRAPHIES'
README_FILE = os.path.join(os.path.dirname(__file__), 'README.md')
LONG_DESCRIPTION = open(README_FILE).read()
AUTHOR = 'Manuel Sanchez del Rio'
AUTHOR_EMAIL = 'msanchezdelrio@gmail.com'
URL = 'https://github.com/srio/OASYS2-PHOTOLAB'
DOWNLOAD_URL = 'https://github.com/srio/OASYS2-PHOTOLAB'
LICENSE = 'MIT'

KEYWORDS = (
    'photography',
    'pillow',
    'rawpy',
    'opencv-python',
    'oasys2',
)

CLASSIFIERS = (
    'Development Status :: 4 - Beta',
    'Environment :: X11 Applications :: Qt',
    'Environment :: Console',
    'Environment :: Plugins',
    'Programming Language :: Python',
    'Programming Language :: Python :: 3',
    'Intended Audience :: Science/Research',
)


SETUP_REQUIRES = (
                  'setuptools',
                  )

INSTALL_REQUIRES = (
                    'oasys2>=0.0.19',
                    'matplotlib',
                    'numpy',
                   )

PACKAGES = find_packages(exclude = ('*.tests', '*.tests.*', 'tests.*', 'tests'), )

PACKAGE_DATA = {
    "orangecontrib.photolab.widgets.tools":["icons/*.png", "icons/*.jpg"],
    "orangecontrib.photolab.widgets.viewers":["icons/*.png", "icons/*.jpg"],
    "orangecontrib.photolab.widgets.filters":["icons/*.png", "icons/*.jpg"],
}

ENTRY_POINTS = {
    'oasys2.addons' : ("PHOTO LAB = orangecontrib.photolab", ),
    'oasys2.widgets' : (
        "Photo Lab Viewers = orangecontrib.photolab.widgets.viewers",
        "Photo Lab Tools = orangecontrib.photolab.widgets.tools",
        "Photo Lab Filters = orangecontrib.photolab.widgets.filters",
    ),
    'oasys2.menus' : ("photolabmenu = orangecontrib.photolab.menu",),
}

if __name__ == '__main__':
    setup(
          name = NAME,
          version = VERSION,
          description = DESCRIPTION,
          long_description = LONG_DESCRIPTION,
          long_description_content_type='text/markdown',
          author = AUTHOR,
          author_email = AUTHOR_EMAIL,
          url = URL,
          download_url = DOWNLOAD_URL,
          license = LICENSE,
          keywords = KEYWORDS,
          classifiers = CLASSIFIERS,
          packages = PACKAGES,
          package_data = PACKAGE_DATA,
          setup_requires = SETUP_REQUIRES,
          install_requires = INSTALL_REQUIRES,
          entry_points = ENTRY_POINTS,
          include_package_data = True,
          zip_safe = False,
          )
