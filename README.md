# Computer Vision Tasks

## Description
Image processing algorithms using OpenCV.

## Dependencies
```bash
pip install opencv-python numpy
```

## Tasks

### zadanie1.py
Count blue and yellow balls in image.

**Features:**
- HSV color space detection
- Contour filtering by shape and size
- Blue-to-yellow ratio calculation

**Run:**
```bash
python zadanie1.py
```

**Output:**
- Blue to yellow ratio
- Blue ball count
- Yellow ball count

### zadanie2.py
Count red M&M candies in image.

**Features:**
- Red color detection (dual HSV range)
- Area-based contour filtering
- Object center coordinates

**Run:**
```bash
python zadanie2.py
```

**Output:**
- Red M&M count
- Center coordinates [x, y] for each object

## Structure
```
comp-vision-2/
├── zadanie1.py      # Ball detection
├── zadanie2.py      # M&M detection
├── img.png          # Image for zadanie1
└── image.png        # Image for zadanie2
```
