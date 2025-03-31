import grpc

# import the generated classes
import image_pb2
import image_pb2_grpc

# data encoding
import numpy as np
from PIL import Image
import time

# open a gRPC channel
channel = grpc.insecure_channel('127.0.0.1:5005')

# create a stub (client)
stub = image_pb2_grpc.ImageServerStub(channel)

# encoding image/numpy array
t1 = time.time()
img = Image.open('flux-nf4-dev-loaded.png')
frame = np.array(img)

# create a valid request message
image_req = image_pb2.FluxImage(name="fluxImage", type="png", dimension=frame.shape, data=frame.tobytes())

# make the call
stub.setImage(image_req)

t2 = time.time()

print(t2 - t1)
