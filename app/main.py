from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Planificador de Tareas - MVP")

@app.get("/")
def root():
    return {"message": "Bienvenido al Planificador de Tareas 🚀"}

# 🔹 Punto de entrada para ejecutar directamente el servidor
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
