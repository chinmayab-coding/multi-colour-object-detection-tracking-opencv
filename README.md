# multi-colour-object-detection-tracking-opencv
A real-time computer vision system that detects and tracks multiple coloured objects using Python and OpenCV. The program identifies objects based on HSV colour segmentation and displays their bounding box, colour name, and center coordinates.

Multi-Colour Object Detection and Tracking using OpenCV

Project Overview

This project demonstrates a real-time computer vision system that detects and tracks objects of different colours using a webcam. The program processes live video frames, identifies coloured objects based on HSV colour segmentation, and tracks their positions by drawing bounding boxes and calculating their center coordinates.

The system can detect multiple coloured objects simultaneously and display their position in real time.

Technologies Used

- Python
- OpenCV
- NumPy

Features

- Real-time webcam video processing
- Multi-colour object detection (Red, Blue, Green, Yellow)
- Bounding box generation around detected objects
- Center coordinate calculation of objects
- Real-time object tracking
- Noise reduction for stable detection

How the System Works

1. The webcam captures live video frames.
2. Frames are converted from BGR colour space to HSV colour space.
3. Colour segmentation is performed to isolate specific colours.
4. Contours of detected coloured regions are identified.
5. Bounding boxes are drawn around objects.
6. The center coordinates of the objects are calculated and displayed.

How to Run the Program

Step 1: Install Python

Make sure Python is installed on your system.

Step 2: Install Required Libraries

Open a terminal or command prompt and install the required libraries:

pip install opencv-python numpy

Step 3: Download or Clone the Repository

Download the project files or clone the repository using:

git clone <repository-url>

Step 4: Navigate to the Project Folder

Move into the project directory:

cd multi-color-object-tracking

Step 5: Run the Program

Run the Python file:

python multi_colour_object_detection_tracking_opencv.py

Step 6: Using the Program

- Your webcam will open automatically.
- Show coloured objects (red, blue, green, or yellow) in front of the camera.
- The program will detect and track them in real time.
- The colour name and center coordinates of the object will be displayed on the screen.

Step 7: Exit the Program

Applications

This type of colour-based object detection system can be used in:

- Robotics and autonomous systems
- Object tracking applications
- Industrial automation
- Computer vision learning projects


Author
Chinmaya B
