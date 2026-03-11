import cv2
import numpy as np

# -------------------------------
# Multi-Colour Object Detection & Tracking
# High Sensitivity + High Stability Version
# -------------------------------

# Open webcam
cap = cv2.VideoCapture(0)

cv2.namedWindow("Multi-Colour Object Tracking", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Multi-Colour Object Tracking", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

# Using YOUR original HSV colour ranges for your preferred sensitivity
colors = {
    "Red": ([0, 120, 70], [10, 255, 255]),
    "Blue": ([94, 80, 2], [126, 255, 255]),
    "Green": ([40, 40, 40], [80, 255, 255]),
    "Yellow": ([20, 100, 100], [30, 255, 255])
}

# Define kernel for morphological operations
kernel = np.ones((5, 5), np.uint8)

while True:
    # Capture frame from webcam
    ret, frame = cap.read()
    if not ret:
        break
        
    # 1. Blur the original frame slightly to stabilize sensor noise BEFORE color detection
    blurred_frame = cv2.GaussianBlur(frame, (5, 5), 0)

    # Convert BGR frame to HSV colour space
    hsv = cv2.cvtColor(blurred_frame, cv2.COLOR_BGR2HSV)

    # Loop through defined colours
    for color_name, (lower, upper) in colors.items():

        lower = np.array(lower)
        upper = np.array(upper)

        # Create mask for the specific colour
        mask = cv2.inRange(hsv, lower, upper)
        
        # 2. Add the upper range for Red to prevent Red from flickering/failing
        if color_name == "Red":
            upper_red_lower = np.array([170, 120, 70])
            upper_red_upper = np.array([180, 255, 255])
            mask2 = cv2.inRange(hsv, upper_red_lower, upper_red_upper)
            mask = cv2.add(mask, mask2)

        # 3. Advanced Morphological Smoothing (This stops the flickering bounding boxes)
        # MORPH_OPEN replaces erode+dilate (removes background static/noise)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        # MORPH_CLOSE fills in gaps INSIDE the object, stopping the box from jittering/splitting
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

        # Find contours of detected objects
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            area = cv2.contourArea(contour)

            # 4. Using YOUR area threshold (500) to maintain your preferred proximity detection
            if area > 500:
                # Bounding box
                x, y, w, h = cv2.boundingRect(contour)

                # Draw rectangle around object
                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

                # Calculate centre coordinates
                cx = int(x + w/2)
                cy = int(y + h/2)

                # Draw centre point
                cv2.circle(frame, (cx,cy), 5, (255,0,0), -1)

                # Display colour and coordinates
                text = f"{color_name} ({cx},{cy})"

                cv2.putText(frame, text,
                            (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0,255,0),
                            2)

                # Print coordinates in terminal (Optional: comment this out if it spams too fast)
                print(f"{color_name} Center Coordinates: {cx}, {cy}")

    # Show processed frame
    cv2.imshow("Multi-Colour Object Tracking", frame)

    # Exit when 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release webcam and close windows
cap.release()
cv2.destroyAllWindows()