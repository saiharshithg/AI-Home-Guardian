from camera.stream import Camera

print("====================================")
print("     AI HOME GUARDIAN STARTING")
print("====================================")

camera = Camera()

camera.connect()

print("Camera is ready!")

camera.release()