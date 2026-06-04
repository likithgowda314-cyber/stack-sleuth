from setuptools import setup, find_packages

setup(
    name="stack-sleuth",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "rich>=13.7.0",
        "requests>=2.31.0"
    ],
    entry_points={
        "console_scripts": [
            "sleuth=stack_sleuth.cli:main",
        ],
    },
)
