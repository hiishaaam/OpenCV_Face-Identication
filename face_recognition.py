import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
glasses = cv2.imread("coolglass.png", cv2.IMREAD_UNCHANGED)

if glasses is None:
    print("❌ PNG missing")
    exit()

cap = cv2.VideoCapture(0)

# Store previous positions for smoothing
prev_faces = []

def smooth_faces(new_faces, prev_faces, alpha=0.6):
    """ Smooth bounding boxes using weighted average """
    if len(prev_faces) == 0:
        return new_faces

    smoothed = []
    for i, (x,y,w,h) in enumerate(new_faces):
        if i < len(prev_faces):
            px,py,pw,ph = prev_faces[i]
            nx = int(alpha*px + (1-alpha)*x)
            ny = int(alpha*py + (1-alpha)*y)
            nw = int(alpha*pw + (1-alpha)*w)
            nh = int(alpha*ph + (1-alpha)*h)
            smoothed.append((nx,ny,nw,nh))
        else:
            smoothed.append((x,y,w,h))
    return smoothed

while True:
    ret, frame = cap.read()
    if not ret: break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = list(face_cascade.detectMultiScale(gray, 1.3, 5))
    faces = smooth_faces(faces, prev_faces)   # reduce flickering
    prev_faces = faces

    for (x,y,w,h) in faces:
        # Resize glasses
        gw = int(w * 1.15)
        gh = int(h * 0.45)
        resized = cv2.resize(glasses, (gw, gh))

        # Position slightly above center
        x_offset = x - int(w*0.07)
        y_offset = y + int(h*0.32)

        # Boundary safety
        if x_offset < 0 or y_offset < 0 or x_offset+gw>frame.shape[1] or y_offset+gh>frame.shape[0]:
            continue

        alpha = resized[:,:,3]/255.0
        rgb = resized[:,:,:3]

        for c in range(3):
            frame[y_offset:y_offset+gh, x_offset:x_offset+gw, c] = \
                rgb[:,:,c]*alpha + frame[y_offset:y_offset+gh, x_offset:x_offset+gw, c]*(1-alpha)

    cv2.imshow("Stable Multi Face Glass Overlay", frame)

    if cv2.waitKey(1)==ord('q'): break

cap.release()
cv2.destroyAllWindows()
