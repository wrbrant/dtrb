"setup this package"
from setuptools import setup, find_packages

def read_requirements():
    "read the requirements.txt file and return a list of dependencies"
    with open('requirements.txt', 'r', encoding='utf-8') as f:
        return f.read().splitlines()

setup(
    name='dtrb',
    version='1.0.0',
    packages=find_packages(),
    install_requires=read_requirements(),
)