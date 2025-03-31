<<<<<<< HEAD
# AI Paint

---

### Tested environment:

- CPU: AMD 5600X
- RAM: 32GB
- GPU: NVIDIA RTX 3070 (8GB)

---

### Dependencies:

- Python (3.10 recommended)
- CUDA
- cuDNN

The only dependencies you need to install manually are
[CUDA](https://developer.nvidia.com/cuda-downloads), and
[cuDNN](https://developer.nvidia.com/rdp/cudnn-download).
You need an [NVIDIA account](https://developer.nvidia.com/) to download cuDNN.
After installation, copy and paste all cuDNN files into the CUDA Toolkit path.
Run nvcc --version in CMD to verify that CUDA is properly installed.

---

### Run:
All procedures are based on Windows.
It requires about 50GB of free disk space.

1. Create Python virtual environment in the flux folder.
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
4. Run flux source code.
```
python flux_generation_nf4.py
```

---

### Notes:

I've tested with num_inference_steps=4 and num_inference_steps=50.
4 iterations takes about 6:40 of processing time (100s/it), and 50 iterations
should take about 1:15:00 (90s/it), but it seems like the preparation time takes about 10-20 hours.
In general, as num_inference_steps increases, the quality of the image improves.
The system RAM takes about 6-8GB and mostly VRAM determines the performance of image generation.
If it runs with better GPU or change some parameters would improve the performance.
||||||| empty tree
=======
# AI Paint

---

### Tested environment:

- CPU: AMD 5600X
- RAM: 32GB
- GPU: NVIDIA RTX 3070 (8GB)

---

### Dependencies:

- Python (3.10 recommended)
- CUDA
- cuDNN

The only dependencies you need to install manually are
[CUDA](https://developer.nvidia.com/cuda-downloads), and
[cuDNN](https://developer.nvidia.com/rdp/cudnn-download).
You need an [NVIDIA account](https://developer.nvidia.com/) to download cuDNN.
After installation, copy and paste all cuDNN files into the CUDA Toolkit path.
Run nvcc --version in CMD to verify that CUDA is properly installed.

---

### Run:
All procedures are based on Windows.
It requires about 50GB of free disk space.

1. Create Python virtual environment in the flux folder.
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
4. Run flux source code.
```
python flux_generation_nf4.py
```

---

### Notes:

I've tested with num_inference_steps=4 and num_inference_steps=50.
50 iterations takes about 5:30 of processing time (avg of 6.6s/it).
In general, as num_inference_steps increases, the quality of the image improves.
The system RAM takes about 6-8GB and mostly VRAM determines the performance of image generation.
If it runs with better GPU or change some parameters would improve the performance.
>>>>>>> 2bab29123377aee040eb678c198d3e247dd89907
