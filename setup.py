from setuptools import setup, find_packages

setup(
    name='mergefiles',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['chardet==5.2.0'],
    entry_points={
        'console_scripts': [
            'mergefiles = mergefiles.main:main',
        ],
    },
)
