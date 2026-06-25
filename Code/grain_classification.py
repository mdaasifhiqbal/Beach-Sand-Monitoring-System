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

fine = 0
medium = 0
coarse = 0

for contour in contours:

    area = cv2.contourArea(contour)

    if area > 20:

        if area < 50:
            fine += 1

        elif area < 150:
            medium += 1

        else:
            coarse += 1

total = fine + medium + coarse

print("\n----- Grain Classification -----")

print("Fine Sand   :", fine)
print("Medium Sand :", medium)
print("Coarse Sand :", coarse)

print("Total Grains:", total)

if total > 0:
    print("\nPercentages")

    print("Fine %   :", round((fine/total)*100, 2))
    print("Medium % :", round((medium/total)*100, 2))
    print("Coarse % :", round((coarse/total)*100, 2))