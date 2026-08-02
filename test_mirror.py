import cv2
import numpy as np

# Boot your laptop's integrated camera array
cap = cv2.VideoCapture(0)

print("System Active — Hold up a bright colored object to track position.")
print("Press the 'q' key to safely close the tracking window.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # 1. Flip the video feed horizontally to create the therapeutic visual mirror
    frame = cv2.flip(frame, 1)
    
    # 2. Convert color space from BGR to HSV for robust color isolate tracking
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # 3. Define color thresholds (This matches bright blue objects!)
    lower_blue = np.array([100, 150, 50])
    upper_blue = np.array([140, 255, 255])
    
    # 4. Create a binary threshold mask map filtering out everything but blue items
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    # Clean up random background noise speckles 
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)
    
    # 5. Extract coordinate shapes out of the isolated color mass
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # If a tracking object is actively visible in front of the lens
    if len(contours) > 0:
        # Find the largest matching color cluster area on screen
        largest_contour = max(contours, key=cv2.contourArea)
        
        if cv2.contourArea(largest_contour) > 500: # Filter out tiny noise dots
            # Calculate center coordinate masses
            ((x, y), radius) = cv2.minEnclosingCircle(largest_contour)
            
            # Target Gesture Met: Render a solid Red Circle Alert directly on screen
            cv2.circle(frame, (int(x), int(y)), int(radius), (0, 0, 255), -1)
            
            # (When your hardware arrives, this is where we send the serial token string to Arduino)
            # print("Target Movement Met -> Haptic On ('H')")

    # Display the final therapeutic tracking interface screen layout
    cv2.imshow('HaptiMirror Framework - Python Testing Viewport', frame)
    
    # Safely exit if window is closed or 'q' key is pressed
    if cv2.getWindowProperty('HaptiMirror Framework - Python Testing Viewport', cv2.WND_PROP_VISIBLE) < 1:
        break
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
