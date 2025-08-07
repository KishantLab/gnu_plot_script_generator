# from setuptools import setup, find_packages

# setup(
#     name="gnuplot_gen",
#     version="0.1",
#     packages=find_packages(),
#     entry_points={
#         "console_scripts": [
#             "gnuplot-gen = gnuplot_gen.cli:main"
#         ]
#     },
#     install_requires=[],
# )

from setuptools import setup, find_packages

setup(
    name="gnuplot_gen",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'gnuplot-gen=gnuplot_gen.cli:main',
        ],
    },
    install_requires=[],
    author="KISHAN TAMBOLI",
    description="CLI-based GNUPlot script generator with auto-header detection",
)

