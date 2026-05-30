# AI Cat vs Dog Classifier

A Computer Vision project built with TensorFlow and Python that classifies images as cats or dogs using a Convolutional Neural Network (CNN).

## Overview

This project was developed to explore image classification using Deep Learning.

The model was trained on 20,000 images from the Cats vs Dogs dataset and can predict whether a new image contains a cat or a dog, providing a confidence score for each prediction.

## Features

* Binary image classification (Cat / Dog)
* Convolutional Neural Network (CNN)
* Confidence score for predictions
* TensorFlow & Keras implementation
* Custom image testing

## Technologies Used

* Python
* TensorFlow
* Keras
* NumPy
* Computer Vision

## Dataset

Dataset used:

Cats vs Dogs Dataset from Kaggle

* 20,000 training images
* 2 classes:

  * Cat
  * Dog

## Model Performance

Final training accuracy:

**86.3%**

## Screenshots

### Training Process

![Training](screenshots/training.png)

### Prediction Example

![Prediction](screenshots/prediction.png)

Example output:

```text
Predizione: dog
Confidenza: 98.35%
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/image-classifier.git
cd image-classifier
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Training

Place the dataset inside:

```text
dataset/
├── cats/
└── dogs/
```

Run:

```bash
python train.py
```

## Prediction

Place an image inside the project folder and run:

```bash
python predict.py
```

Example:

```text
Inserisci il nome della foto: test.jpg
Predizione: dog
Confidenza: 98.35%
```

## Future Improvements

* Validation dataset
* Data augmentation
* Improved CNN architecture
* Web interface with Flask
* Model deployment