# gRPC with Protocol Buffer in Python

---

### Run:
All procedures are based on Windows.

1. Create Python virtual environment in the grpc folder.
```
python -m venv .venv
```
2. Activate Python virtual environment.
```
.venv\Scripts\activate
```
3. Install all dependencies.
```
pip install -r requirements.txt
```
4. Compile Protocol Buffer source code.
```
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. image.proto
```
5. Run server first.
```
python server.py
```
6. Run client to test.
```
python client.py
```

---

### Notes:

This is a first implementation of data serialization and communication
using protocol buffer and gRPC. image.proto contains array of image in bytes,
and size of the image in width and height. client.py converts an image to numpy array
and calls the server procedure with the request message containing the image information.
server.py listens to clients and converts back to the original image from bytes.
In a future, image can be accessed directly from buffer results instead of local file.
