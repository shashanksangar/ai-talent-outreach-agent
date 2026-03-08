from setuptools import setup, find_packages

setup(
    name="ai-talent-outreach-agent",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "anthropic",
        "requests",
        "python-dotenv",
        "jinja2",
    ],
    entry_points={
        "console_scripts": [
            "outreach-agent=src.outreach_agent:main",
        ],
    },
    python_requires=">=3.8",
)