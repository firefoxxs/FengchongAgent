from PIL import Image
img = Image.new("RGB", (120, 80), (30, 144, 255))
img.save("pyrun_artifact_test.png")
print("saved pyrun_artifact_test.png")