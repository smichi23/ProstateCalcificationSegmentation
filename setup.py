from setuptools import setup, find_packages

setup(
    name="prostate-calcification-segmentation",
    version="0.0.1",
    author="Samuel Ouellet",
    author_email="samuel.ouellet.10@ulaval.ca",
    description="Segmenting calcification by applying threshold and covering sources with a mask at source positions",
    url="https://gitlab.chudequebec.ca/sam23/prostatecalcificationsegmentation.git",
    classifiers=[
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: GNU Affero General Public License v3.0",
        "Operating System :: OS Independent",
    ],
    license_files=('LICENSE.txt',),
    packages=find_packages(),
    python_requires=">=3.12",
    install_requires=['dicom_rt_context_extractor @ git+https://gitlab.chudequebec.ca/sam23/dicom_rt_context_extractor.git@python_3_12_support',
                      'scikit-image==0.22.0']
)
