from setuptools import setup, find_packages

setup(
    name="sonicare-bletb",
    version="0.0.8",
    description="Python library to interact with Sonicare BLE toothbrushes",
    author="Patrick Kalka",
    packages=find_packages(),
    install_requires=[
        "bleak",
        "bleak-retry-connector"
    ],
    python_requires=">=3.9",
)