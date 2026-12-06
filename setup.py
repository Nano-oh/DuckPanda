from setuptools import setup, find_packages

setup(
    name="duckpanda",
    version="0.1.0",
    description="Rubber-duck explanation scorer (1-100) for pandas data-cleaning code.",
    author="DABLIO, Danecou James,"
            "GALARIO, Bhoy Jeorge,"
            "MARTINEZ, Johnreck R"
            "PAULIN, Shann NJ2 S.,"
            "RONDINA, Juliana Rose Mae A"
    packages=find_packages(include=["duckpanda*"]),
    python_requires=">=3.9",
)