import cv2

img = cv2.imread("dataset/sand1.jpg")

if img is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5, 5), 0)

edges = cv2.Canny(blur, 50, 150)

contours, hierarchy = cv2.findContours(
    edges,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

areas = []

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 20:
        areas.append(area)

print("Valid Grains Found:", len(areas))

if len(areas) > 0:
    print("Smallest Grain Area:", min(areas))
    print("Largest Grain Area:", max(areas))
    print("Average Grain Area:", sum(areas)/len(areas))