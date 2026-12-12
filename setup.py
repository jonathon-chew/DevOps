
from setuptools import find_packages
from setuptools import setup

setup (
    name="DevOps",
    version="",
    description="",
    author="Jonathon Chew",
    author_email="jonchew626@hotmail.com",
    url="",
    package_dir={"": "src"},
    packages=find_packages(where="src", exclude=("tests*",)),
	entry_points={
        "console_scripts": [
            "DevOps=DevOps.main:main",
        ],
    },
)
	