import grpc
from concurrent import futures
import numpy as np
from PIL import Image
import time

# import the generated classes
import image_pb2
import image_pb2_grpc


# based on .proto service
class FluxImageServicer(image_pb2_grpc.ImageServerServicer):

    def setImage(self, request, context):
        response = image_pb2.EmptyReply()

        # convert back to numpy.ndarray
        ndarray = np.frombuffer(request.data, dtype='uint8')
        ndarray = np.reshape(ndarray, request.dimension)

        # NumPy array to PIL image
        img = Image.fromarray(ndarray)
        img.show()

        # save PIL image
        img.save('FluxImage_from_numpy_array.png', 'PNG')
        return response


# create a gRPC server
server = grpc.server(futures.ThreadPoolExecutor(max_workers=12))

# add the defined class to the server
image_pb2_grpc.add_ImageServerServicer_to_server(
        FluxImageServicer(), server)

# listen on port 5005
print('Starting server. Listening on port 5005.')
server.add_insecure_port('[::]:5005')
server.start()

try:
    while True:
        time.sleep(5)
except KeyboardInterrupt:
    server.stop(0)
