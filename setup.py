from setuptools import setup, find_packages

setup(
    name='sir_simulation',
    version='0.1',
    packages=find_packages(),
    py_modules=['sir_combined_animation'],
    install_requires=[
        'numpy',
        'matplotlib'
    ],
    author='Anshul D. S. Parmar',
    description='Agent-based SIR epidemic simulator with Brownian dynamics',
    license='MIT',
    python_requires='>=3.6',
)
