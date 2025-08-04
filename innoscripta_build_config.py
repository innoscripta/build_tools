"""
This script allows selective builds of ONLYOFFICE repositories by specifying which repos to skip.

Purpose:
--------
Building all ONLYOFFICE components every time can be time-consuming. To optimize the build process,
this script introduces a `SKIP_REPOS` list that lets the team exclude specific repositories from the build.

Usage:
------
- Modify the `SKIP_REPOS` list below to include the names of the repos you want to skip.
- Example: SKIP_REPOS = ['server', 'core', '3p']
- To build everything, set: SKIP_REPOS = []

This improves developer productivity by reducing unnecessary build steps during active development.
"""

# SKIP_REPOS = []
SKIP_REPOS = ['server', 'core', '3p']
