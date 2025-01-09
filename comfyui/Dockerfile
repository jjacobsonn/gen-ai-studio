FROM pytorch/pytorch

# Update package lists and install prerequisites
RUN apt-get update && apt-get install -y git

WORKDIR /app

# Clone repo
RUN git clone https://github.com/comfyanonymous/ComfyUI.git .

RUN pip install -r requirements.txt

# Extra Nodes
RUN git clone https://github.com/ltdrdata/ComfyUI-Manager ./custom_nodes/comfyui-manager

EXPOSE 8188

CMD ["python", "main.py", "--listen"]
