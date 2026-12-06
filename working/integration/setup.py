from setuptools import setup, find_packages

setup(name='integration',
      description='Exercise on pip install for class',
      author='Alessia Perego',
      license='MIT',
      version='0.0.1',
      packages=find_packages(),
      install_requires=['numpy', 'scipy', 'matplotlib'])