from setuptools import setup, find_packages

setup(
    name='resume-tex',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'click',
        'google-genai',
        'google-adk',
        'python-dotenv',
        'pydantic'
    ],
    entry_points={
        'console_scripts': [
            'resume-tex=main:cli',
        ],
    },
)
