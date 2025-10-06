# ---------- Third-Party Libraries and Modules ----------
from fastapi import FastAPI

# ---------- Custom Libraries and Modules ----------
from src.config.index import Config


# ---------- Global Variables ----------
app = FastAPI()
PORT = Config.PORT

# ----------- Base Route -----------
@app.get("/")
def root():
    return {"message": "Welcome to the Server!"}


# ---------- Run the Application ----------
if __name__ == "__main__":
    import uvicorn
    print(f"🚀 Server is running at http://0.0.0.0:{PORT}")

    uvicorn.run("src.api.v1.main:app", host="0.0.0.0" , port=PORT , reload=True)