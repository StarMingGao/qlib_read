from setuptools import setup, Extension
import numpy
import os


def read(rel_path: str) -> str:
    here = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(here, rel_path), encoding="utf-8") as fp:
        return fp.read()


def get_version(rel_path: str) -> str:
    for line in read(rel_path).splitlines():
        if line.startswith("__version__"):
            delim = '"' if '"' in line else "'"
            return line.split(delim)[1]
    raise RuntimeError("Unable to find version string.")


NUMPY_INCLUDE = numpy.get_include()

VERSION = get_version("qlib/__init__.py")


setup(
    version=VERSION,
    ext_modules=[
        Extension(
            "qlib.data._libs.rolling",   # 编译后生成的模块可以这样导入：from qlib.data._libs import rolling
            ["qlib/data/_libs/rolling.pyx"], # Cython 会将 .pyx 文件编译为 C++ 代码（.cpp），再由 C++ 编译器编译为共享库（如 rolling.so 或 rolling.pyd）。
            language="c++",
            include_dirs=[NUMPY_INCLUDE],
        ),
        Extension(
            "qlib.data._libs.expanding",
            ["qlib/data/_libs/expanding.pyx"],
            language="c++",
            include_dirs=[NUMPY_INCLUDE],
        ),
    ],
)
