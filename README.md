# Basic Image Processing Using Filters

This small Python program uses OpenCV to apply one of four filters to an image:

- grayscale
- Gaussian blur
- edge detection
- sharpening

## Setup

Install Python 3, then install OpenCV:

```powershell
python -m pip install opencv-python
```

## Usage

Place an image in this folder and run:

```powershell
python image_filter.py input.jpg --filter blur
```

Change `blur` to `grayscale`, `edges`, or `sharpen` to try another filter.
The program automatically creates an `output` subfolder in the input image's
folder. For example, `input.jpg` with the blur filter is saved as
`output/input_blur.jpg`.

The default filter is grayscale, so this also works:

```powershell
python image_filter.py input.jpg
```
