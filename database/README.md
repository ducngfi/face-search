# Sample Face Database

This folder should contain your face images for the Face Matcher AI application.

## How to Use

1. Add your face images to this folder
2. Supported formats: JPG, PNG, JPEG, GIF
3. Images should contain clear, front-facing faces
4. No specific naming convention required

## Structure

You can organize images in any way:

```
database/
├── person1.jpg
├── person2.png
├── person3.jpg
└── ...
```

Or use subfolders:

```
database/
├── celebrities/
│   ├── actor1.jpg
│   └── actor2.jpg
├── family/
│   ├── photo1.jpg
│   └── photo2.jpg
└── ...
```

DeepFace will search through all images regardless of folder structure.

## Getting Sample Images

You can use any face images for testing. Some sources:

- Your own photos
- Public domain celebrity images
- Stock photo websites (ensure proper licensing)
- The DeepFace repository has test images: https://github.com/serengil/deepface/tree/master/tests/dataset

## Performance Note

- First search will take longer as DeepFace analyzes all images
- A cache file (`.pkl`) will be created for faster subsequent searches
- For best performance, keep images under 2000x2000 pixels
