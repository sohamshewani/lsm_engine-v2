from setuptools import setup, find_packages

setup(
    name='lsm_engine',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['numpy', 'bloomfilter'],
    include_package_data=True,
    python_requires='>=3.6',
    author='Alibaba Cloud',
    author_email='alibaba.cloud@example.com',
    description='An LSM Engine implementation in Python',
    long_description=open('README.md').read(),
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
    keywords='lsm_engine, write-ahead logging, bloom filter, python',
)