"""
TIFF 2D Binning Script

Python version: 3.12.7

Place input TIFF files inside the 'data/' directory.
The script will recursively process all .tif and .tiff files found there.
Output files will be saved alongside the originals.

License: MIT License | Copyright (c) 2026
"""

import os
import sys
from pathlib import Path
from multiprocessing import Pool, cpu_count

import numpy as np
import tifffile


def bin2D(image, factor=4):
    height, width = image.shape

    heightCrop = (height // factor) * factor
    widthCrop = (width // factor) * factor
    image = image[:heightCrop, :widthCrop]

    binnedImage = image.reshape(
        heightCrop // factor, factor,
        widthCrop // factor, factor
    ).mean(axis=(1, 3))  # change to sum if you want

    return binnedImage


def processTiff(inputPath, outputPath, factor=4):
    inputPath = Path(inputPath)
    outputPath = Path(outputPath)
    outputPath.parent.mkdir(parents=True, exist_ok=True)

    print(f"START: {inputPath}", flush=True)

    with tifffile.TiffFile(inputPath) as tif:
        totalPages = len(tif.pages)

        with tifffile.TiffWriter(outputPath, bigtiff=True) as writer:
            for i, page in enumerate(tif.pages):
                image = page.asarray()
                binnedImage = bin2D(image, factor=factor)
                writer.write(binnedImage.astype(image.dtype))

                if i % 500 == 0:
                    print(f"{inputPath} -> page {i}/{totalPages}", flush=True)

    print(f"DONE: {outputPath}", flush=True)


def processWrapper(args):
    inputPath, outputPath, factor = args
    processTiff(inputPath, outputPath, factor=factor)


if __name__ == "__main__":
    factor = 4 ## change as applicable
    tasks = []

    for root, dirs, files in os.walk('data'): ## change as applicable
        print(f'\nDirectory: {root}')

        for f in files:
            if not f.lower().endswith(('.tif', '.tiff')):
                continue

            inputPath = os.path.join(root, f)
            outputPath = os.path.join(root, f[:-4] + '_binned_4x4.tif')
            tasks.append((inputPath, outputPath, factor))

    print(f"\nTotal files: {len(tasks)}", flush=True)

    workers = max(1, min(cpu_count(), len(tasks)))
    print(f'Using {workers} workers', flush=True)

    with Pool(workers) as pool:
        pool.map(processWrapper, tasks)