# Machine Vision Project 1 – Sampling & Quantization

This project demonstrates fundamental image processing techniques used in Machine Vision and Digital Image Processing using Python.

## Project Overview
The project applies image sampling and quantization techniques to grayscale and color images to analyze how image quality changes under different resolutions and color levels.

The program processes images by:
- Down-sampling images using different sampling factors
- Performing grayscale quantization
- Performing color quantization
- Saving processed outputs for comparison and analysis

## Features
- Image sampling and resizing
- Grayscale image quantization
- Color image quantization
- Resolution reduction analysis
- Image quality comparison
- Automated output image generation

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib
- PIL (Python Imaging Library)

## Objectives
- Understand the effects of image sampling and quantization
- Compare image quality at different grayscale levels
- Analyze color reduction techniques
- Demonstrate core Machine Vision image processing concepts

## Results
The project successfully generated:
- Sampling results for factors:
  - 2
  - 4
  - 8
  - 16
  - 32

- Grayscale quantized images with:
  - 128 levels
  - 64 levels
  - 32 levels
  - 16 levels
  - 8 levels
  - 4 levels
  - 2 levels

- Color quantized images with:
  - 64 colors
  - 8 colors

The results demonstrate how image detail, smoothness, and visual quality decrease as sampling and quantization levels are reduced.

## How to Run
Install required libraries:

```bash
pip install opencv-python numpy matplotlib pillow
