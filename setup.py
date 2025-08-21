# setup.py
from setuptools import setup

setup(
    name='fake-imp',
    version='0.1.0',
    description='A fake imp module shim for Python 3.12+ compatibility.',
    author='SivilTaram',
    author_email='liuqian.sea@gmail.com',
    # 告诉 setuptools 这是一个单文件的 Python 模块
    py_modules=['imp'],
)
