"""Setup configuration for domain-checker package."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="domain-checker",
    version="0.1.0",
    author="Shayan Zavvarei",
    author_email="your.email@example.com",
    description="Check domain availability using DNS and WHOIS",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Shayan-Zavvarei/Domain-Checker",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Internet :: Name Service (DNS)",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "dnspython>=2.0.0",
        "python-whois>=0.7.3",
    ],
    entry_points={
        "console_scripts": [
            "domain-checker=domain_checker.cli:main",
        ],
    },
)
