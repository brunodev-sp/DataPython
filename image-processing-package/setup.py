# Indicando a biblioteca setuptools para o desenvolvimento do pacote
from setuptools import setup, find_packages

with open("README.md", "r") as f:
    page_description = f.read()

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="processamento_de_imagens",
    version="0.0.1",
    author="Bruno Silva",
    description="Pacote para Processamento de imagens",
    long_description=page_description,
    long_description_content_type="text/markdown",
    url="https://github.com/brunodev-sp/DataPython",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.8",
)
