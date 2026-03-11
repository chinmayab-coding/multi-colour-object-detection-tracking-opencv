# multi-colour-object-detection-tracking-opencv
A real-time computer vision system that detects and tracks multiple coloured objects using Python and OpenCV. The program identifies objects based on HSV colour segmentation and displays their bounding box, colour name, and center coordinates.


Multi-Colour Object Detection and Tracking using OpenCV

Project Overview

This project implements a real-time computer vision system that detects and tracks multiple coloured objects using a webcam. The program processes live video frames, identifies coloured objects using HSV colour segmentation, and tracks their positions by drawing bounding boxes and calculating their centre coordinates.

The system supports simultaneous detection of Red, Blue, Green, and Yellow objects and provides stable tracking using noise reduction and morphological image processing techniques.

This project demonstrates fundamental computer vision and perception concepts used in robotics and autonomous systems.

---

Technologies Used

- Python
- OpenCV
- NumPy

---

Features

- Real-time webcam video processing
- Multi-colour object detection (Red, Blue, Green, Yellow)
- Bounding box generation around detected objects
- Centre coordinate calculation of objects
- Real-time object tracking
- Noise reduction for stable detection
- Morphological filtering for improved detection stability
- Support for dual HSV range detection for red colour

---

How the System Works

1. The webcam captures live video frames.
2. Each frame is blurred slightly to reduce camera noise.
3. The frame is converted from BGR colour space to HSV colour space.
4. Colour segmentation is applied using predefined HSV ranges.
5. Binary masks are created for each colour.
6. Morphological operations remove noise and improve object stability.
7. Contours of detected coloured regions are identified.
8. Bounding boxes are drawn around the detected objects.
9. The centre coordinates of each object are calculated and displayed in real time.

---

How to Run the Program

Step 1: Install Python

Make sure Python is installed on your system.

Step 2: Install Required Libraries

Open a terminal or command prompt and run:

pip install opencv-python numpy

---

Step 3: Clone the Repository

git clone https://github.com/yourusername/multi-colour-object-tracking.git

---

Step 4: Navigate to the Project Folder

cd multi-colour-object-tracking

---

Step 5: Run the Program

python multi_colour_object_detection_tracking_opencv.py

---

Step 6: Using the Program

- Your webcam will open automatically.
- Show coloured objects (Red, Blue, Green, or Yellow) in front of the camera.
- The program will detect and track them in real time.
- The colour name and centre coordinates of each object will be displayed on the screen.

---

Step 7: Exit the Program

Press Q on the keyboard to close the program.

---

Applications

Colour-based object detection systems are widely used in:

- Robotics and autonomous navigation
- Object tracking systems
- Industrial automation
- Gesture tracking
- Computer vision research and learning projects

---

Author

Chinmaya B
