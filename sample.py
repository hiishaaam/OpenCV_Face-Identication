# img
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (600, 400))
cv2.imshow("My Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()





# Convert Image to Grayscale
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (600, 400))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()




rectangle
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (600, 400))
cv2.rectangle(img, (100, 50), (300, 300), (0,255,0), 5)
cv2.imshow("Rectangle", img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# Put Text on Image
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (600, 400))
cv2.putText(img, "Hello OpenCV!", (50,50),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2)
cv2.imshow("Text", img)
cv2.waitKey(0)
cv2.destroyAllWindows()




# Flip Image
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (600, 400))
flip = cv2.flip(img, 1)
cv2.imshow("Flipped", flip)
cv2.waitKey(0)
cv2.destroyAllWindows()



Blur Image
import cv2
img = cv2.imread("moto.jpeg")
img = cv2.resize(img, (1200, 600))
blur = cv2.GaussianBlur(img, (25,25), 0)
cv2.imshow("Blur", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()