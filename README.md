## ProstateCalcificationSegmentation
This library's goal is to provide a tool to segment prostate calcifications
seen in LDR brachytherapy post implant CT images. 


## License

The ProstateCalcificationSegmentation code (all pieces of code associated with the egs_brachy code system)
is copyrighted Samuel Ouellet. MCDose2Dicom is distributed as free software according to the terms
of the GNU Affero General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option), any later
version (http://www.gnu.org/licenses/).

## Documentation
*Please note that the following documentation was automatically translated from french
text using DeepL. It may contain some errors.

The role of this library is to segment the calcifications present in the prostate. The library comprises a single module, calcification_se-
gmentation and a single function, segmenting_calcification(). Segmentation is performed
by thresholding TDM values while masking sources, a method inspired by Collins Fekete et al. [5]. Thresholding is
configured by default for calcifications with at least at least 10% Ca (280 HU), is applied only to what is contained
within the prostate contour of the prostate to avoid segmentation of the pelvic bones. To remove the sources and their
TDM artifacts, the sources are first masked with cylinders of height h, being by default 5mm, with a radius r, which by
exploration seemed optimal at 2 mm for the 10% Ca threshold. In this study, it is even more important not to bias the
calculation the calculation by adding false calcifications than to slightly underestimate the total volume of
calcifications. To ensure that any small remaining CT artifacts from the sources are not considered as calcifications,
X erosions followed by X dilatations of the morphology module module of scikit-image, X being 2 times by default,
are applied to the remaining binary mask.

### Usage

To come ...

## Installation

To install this package, one can simply use the following command:

```bash
pip install git+https://gitlab.chudequebec.ca/sam23/prostatecalcificationsegmentation.git
```
Please note that this package was developped using Python 3.8. It is not guaranteed to work with other versions of Python.

## Contact

For more information about ProstateCalcificationSegmentation please contact:

- Samuel Ouellet <samuel.ouellet.10@ulaval.ca>
- Luc Beaulieu <luc.beaulieu@phy.ulaval.ca>

## Citing ProstateCalcificationSegmentation

Citations of ProstateCalcificationSegmentation use the following reference:

Ouellet, S. et al. A Monte Carlo dose recalculation pipeline for durable datasets: an I-125 LDR prostate brachytherapy use case.   Physics in Medicine & Biology 68, 235001 (2023).

## Reporting Bugs

Please report any issues you find using the [issue
tracker on GitLab](https://gitlab.chudequebec.ca/sam23/prostatecalcificationsegmentation/-/issues)

## Contributing to ProstateCalcificationSegmentation

Bug fixes and additional features are welcomed via pull requests on
Gitlab.

## Commit history (change log)

The complete commit history (i.e., change log) can be consulted https://gitlab.chudequebec.ca/sam23/prostatecalcificationsegmentation/-/commits/master.
Segmenting calcification by applying threshold and covering sources with a mask at source positions