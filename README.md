# TIFF 2D Binning Script

This script performs 2D binning (downsampling) on TIFF images, including multi-page TIFF files. It processes all `.tif` and `.tiff` files within a specified directory and saves the binned output as new TIFF files.

## Features

- Supports multi-page TIFF files
- Fast NumPy-based binning
- Parallel processing using multiple CPU cores
- Preserves original image data type
- Automatically creates output directories if needed

## How It Works

Each image is:
1. Cropped so dimensions are divisible by the binning factor
2. Reshaped into blocks of size `(factor × factor)`
3. Averaged across each block (can be changed to sum)
4. Written to a new TIFF file

## Usage

1. Install dependencies:

```bash
pip install numpy tifffile