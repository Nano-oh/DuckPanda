from setuptools import find_packages, setup

setup(
    name="duckpanda",
    version="0.1.3",
    description="Rubber-duck explanation scorer (1-100) for pandas data-cleaning code.",
    author="Danecou James Dablio, Bhoy Jeorge Galario, Johnreck R. Martinez, Shann NJ2 S. Paulin, Juliana Rose Mae A. Rondina",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.9",
)
