from setuptools import setup, find_packages

setup(
    name="my-library-package",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "console_scripts": [
            "library-system = main:main",
        ],
    },
    author="Ahmreza Amiri",
    description="A simple library management system",
    url="https://github.com/yourusername/my-library-package",
)