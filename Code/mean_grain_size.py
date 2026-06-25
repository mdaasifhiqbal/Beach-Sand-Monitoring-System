import cv2

img = cv2.imread("dataset/sand1.jpg")

if img is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5,5), 0)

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

if len(areas) > 0:

    mean_area = sum(areas) / len(areas)

    print("\n----- Grain Statistics -----")

    print("Total Grains :", len(areas))
    print("Smallest Area:", round(min(areas), 2))
    print("Largest Area :", round(max(areas), 2))
    print("Mean Area    :", round(mean_area, 2))

else:

    print("No valid grains found.")