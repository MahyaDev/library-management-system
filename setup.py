from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name='library_management_system',
    version='0.1.0',
    author='MahyaDev',
    description='A simple Python package for building and managing a Library Management System.',
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MahyaDev/library-management-system",
    packages=find_packages(),
    python_requires=">=3.8"
)