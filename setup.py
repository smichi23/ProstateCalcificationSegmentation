from setuptools import setup, find_packages

setup(
    name="prostate-calcification-segmentation",
    version="0.0.1",
    author="Samuel Ouellet",
    author_email="samuel.ouellet.10@ulaval.ca",
    description="Segmenting calcification by applying threshold and covering sources with a mask at source positions",
    url="https://gitlab.chudequebec.ca/sam23/prostatecalcificationsegmentation.git",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=['scikit-image']
)
