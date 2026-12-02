from setuptools import setup, find_packages

setup(
    name="unityagents",
    version="0.4.0",
    description="Unity Machine Learning Agents (modernized for Python 3.12+ with pure-Python grpclib)",
    license="Apache License 2.0",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.26.0",
        "Pillow>=10.0.0",
        "grpclib>=0.4.7",
        "protobuf>=4.25.0",
    ],
)
