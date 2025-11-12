from setuptools import setup, find_packages

setup(
    name="neuroscope",
    version="1.0.0",
    author="Zain",
    description="Stunning neural network visualizer with animated neurons and particles",
    packages=find_packages(),
    install_requires=[
        "pygame>=2.0.0",
        "numpy>=1.20.0"
    ],
    python_requires=">=3.6",
)
