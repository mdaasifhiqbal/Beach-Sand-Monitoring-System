import cv2

# Load image
img = cv2.imread("dataset/sand1.jpg")
print(img is None)

# Check image loaded
if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Remove noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Detect edges
edges = cv2.Canny(blur, 50, 150)

# Find contours
contours, hierarchy = cv2.findContours(
    edges,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

# Copy original image
output = img.copy()

# Draw contours
cv2.drawContours(output, contours, -1, (0, 255, 0), 1)

# Save result
cv2.imwrite("Output/contours_sand1.jpg", output)

print("Number of contours found:", len(contours))
print("Contour image saved successfully")