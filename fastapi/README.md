# AI-Paint FastAPI Backend (Endpoints - API Contract)

This is the **backend API** for AI-Paint, responsible for **handling image generation requests**. It connects to **Duke's Streamlit frontend** and will later integrate with **Moon’s CUDA/gRPC model** and **Spencer + Mike's endpoints**.


## **Project Structure**

```
/fastapi
│── /app                # Main FastAPI app
│   │── /api            # API routes (endpoints)
│   │   ├── routes.py
│   │── /services       # Business logic (image gen, gRPC)
│   │   ├── image_service.py
│   │── /models         # Pydantic schemas (data validation)
│   │   ├── schemas.py
│   │── main.py         # FastAPI entrypoint
│── Dockerfile          # Containerization setup
│── requirements.txt    # Dependencies
│── README.md           # This file
```

## **How It Works**

### **What It Does**
- Accepts **text prompts** from Duke’s Streamlit frontend.  
- **Returns a placeholder image** for now.  
- Will later **connect to Moon’s CUDA model via gRPC**. 

## **API Endpoints**
- **`GET /health-check`** → Returns `"status": "running"`  
- **`POST /generate-image`** → Accepts a prompt, returns a **base64-encoded image (placeholder for now)**  

## **Next Steps**
**1. Test FastAPI & Streamlit together**  
**2. Prepare for CUDA model integration**  
**3. Deploy using Docker**  
