
# FTIR Data Analysis with Python and `opusFC`

This repository demonstrates a Python workflow for reading and processing native Bruker OPUS FT-IR files. It imports sample and background spectra with [`opusFC`](https://pypi.org/project/opusFC/), calculates normalized absorbance, and generates a high-resolution figure for further analysis or reporting.

The included example data were acquired with a [Bruker VERTEX 70 FT-IR spectrometer](https://www.bruker.com/en/products-and-solutions/infrared-and-raman/ft-ir-research-spectrometers/vertex-research-ft-ir-spectrometer.html) using Bruker OPUS software.

## What the script does

The workflow:

1. Reads native Bruker OPUS sample and background files
2. Extracts the wavenumber and intensity data from each file
3. Calculates absorbance as

   $$
   A(\tilde{\nu})=-\log_{10}\left(\frac{I_{\mathrm{sample}}}{I_{\mathrm{background}}}\right)
   $$

4. Normalizes the absorbance spectrum to its maximum value
5. Plots the sample and background signals alongside the processed absorbance spectrum
6. Saves the figure as a 600 dpi PNG file

## Example output

![Background and sample FT-IR signals with the normalized cyanophenol absorbance spectrum](absorbancecyanophenol.png)

## Repository contents

| File | Description |
| --- | --- |
| `Opus FC.py` | Python script for importing, processing, and plotting the FT-IR data |
| `sample.0` | Example sample spectrum in the native Bruker OPUS format |
| `background.0` | Example background spectrum in the native Bruker OPUS format |
| `data.txt` | Example two-column spectral dataset |
| `absorbancecyanophenol.png` | Figure generated from the example cyanophenol data |

## Requirements

- Python 3
- [`opusFC`](https://pypi.org/project/opusFC/)
- NumPy
- pandas
- Matplotlib

Install the required packages with:

```bash
python -m pip install opusFC numpy pandas matplotlib
```

## Usage

Clone the repository and enter its directory:

```bash
git clone https://github.com/arunakumarasiri/FTIR-data-analysis-with-OPUS-FC.git
cd FTIR-data-analysis-with-OPUS-FC
```

Edit these variables in `Opus FC.py` if you want to analyze different files:

```python
sampleName = "cyanophenol"
backgroundFile = "background.0"
sampleFile = "sample.0"
```

Run the analysis:

```bash
python "Opus FC.py"
```

The script creates a file named `absorbance<sampleName>.png` in the working directory. With the included example, the output is `absorbancecyanophenol.png`.

## Current scope

The current script provides OPUS-file import, absorbance calculation, normalization, and visualization. It assumes that the sample and background spectra use the same wavenumber grid and selects the first data block returned by `opusFC`.

Because the absorbance is normalized to its maximum value, the resulting spectrum represents relative rather than absolute absorbance. Baseline correction, peak fitting, batch processing, and optical-constant retrieval are not implemented in the current public script.

## Scientific context

This data-processing work supports research involving quantitative vibrational spectroscopy and nonlinear optical analysis. The associated publication describes a more advanced model that combines Faddeeva line-shape fitting with Fresnel reflection calculations to reconstruct the wavelength-dependent complex refractive index of cyanophenol from ATR-IR absorbance data.

**Associated publication:**  
A. Kumarasiri, P. Yang, and D. K. Hore, â€œSecond-Order Nonlinear Optics as an Orientation-Independent Probe of Molecular Environments at Interfaces,â€ *The Journal of Physical Chemistry Letters* **14**, 4449â€“4453 (2023). [https://doi.org/10.1021/acs.jpclett.3c00771](https://doi.org/10.1021/acs.jpclett.3c00771)

## Author

[Aruna Kumarasiri](https://github.com/arunakumarasiri)
