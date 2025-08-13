import matplotlib.pyplot as plt
import cv2

# File paths (adjust names if needed)
original_path = "Original_image/image1.jpg"
lsb_path = "Encoded_image/lsb_image1.jpg"
dct_path = "Encoded_image/dct_image1.jpg"

# Read images using OpenCV
original = cv2.imread(original_path)
lsb = cv2.imread(lsb_path)
dct = cv2.imread(dct_path)

# Convert BGR (OpenCV default) to RGB for matplotlib
original = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
lsb = cv2.cvtColor(lsb, cv2.COLOR_BGR2RGB)
dct = cv2.cvtColor(dct, cv2.COLOR_BGR2RGB)

# Plot images
fig, axs = plt.subplots(3, 1, figsize=(6, 12))

axs[0].imshow(original)
axs[0].set_title("ORIGINAL", fontsize=16, fontweight='bold')
axs[0].axis('off')

axs[1].imshow(lsb)
axs[1].set_title("LSB", fontsize=16, fontweight='bold')
axs[1].axis('off')

axs[2].imshow(dct)
axs[2].set_title("DCT", fontsize=16, fontweight='bold')
axs[2].axis('off')

plt.tight_layout()
plt.savefig("comparison_image.jpg", dpi=300)  # Save the comparison
plt.show()
