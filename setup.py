# -*- coding: utf-8 -*-

from setuptools import setup, find_packages


def readme():
  with open('README.md') as f:
    return f.read()


setup(
  name='python-dialpad-httpx-open',
  version='1.0.0',
  description='A clone of the python wrapper for the Dialpad REST API',
  long_description=readme(),
  long_description_content_type="text/markdown",
  author='Gauresh Shirodkar',
  author_email='gshirodkar@dialpad.com',
  license='MIT',
  url='https://github.com/gaureshdialpad/dialpad-python-sdk-async',
  install_requires=[
    'cached-property',
    'certifi',
    'chardet',
    'idna',
    'httpx',
    'urllib3'
  ],
  include_package_data=True,
  packages=find_packages()
)
