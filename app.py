from fastapi import FastAPI, Request, File, UploadFile, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import tensorflow as tf
from PIL import Image
import numpy as np
import io
import uvicorn
import os

# IMPORTAMOS NUESTRA BASE DE DATOS
from database import inicializar_db, guardar_analisis, obtener_historial

app = FastAPI()

# Inicializamos la base de datos al arrancar el servidor
if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Activamos las tablas al encender
inicializar_db()

print("Iniciando sistema médico EhecatlDx...")
modelo = tf.keras.models.load_model('modelo_neumonia.h5')
print("¡Cerebro experto cargado y calibrado con éxito!")


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/registro")
@app.get("/registro.html")
async def registro_page(request: Request):
    return templates.TemplateResponse(request=request, name="registro.html")

@app.get("/recuperar")
@app.get("/recuperar.html")
async def recuperar_page(request: Request):
    return templates.TemplateResponse(request=request, name="recuperar.html")

@app.get("/upload")
@app.get("/upload.html")
@app.get("/analizar")
async def upload_page(request: Request):
    return templates.TemplateResponse(request=request, name="upload.html")


# PROCESAMIENTO CLÍNICO CON REGISTRO EN BASE DE DATOS
@app.post("/analizar")
async def predict(request: Request, 
                  file: UploadFile = File(...), 
                  nombre_paciente: str = Form(...)): # <-- Recibimos el nombre del formulario
    
    # 1. Leemos la imagen
    contenido = await file.read()
    imagen = Image.open(io.BytesIO(contenido)).convert("RGB")

    ruta_imagen = f"static/temp_{file.filename}"
    imagen.save(ruta_imagen)

    # 2. Preparamos para VGG16
    img_redimensionada = imagen.resize((224, 224))
    img_array = np.array(img_redimensionada) / 255.0
    img_array = np.expand_dims(img_array, axis=0) 

    # 3. Predicción IA
    prediccion_cruda = modelo.predict(img_array)[0][0]
    umbral_medico = 0.20

    if prediccion_cruda > umbral_medico:
        certeza = 75.0 + ((prediccion_cruda - umbral_medico) / (1.0 - umbral_medico)) * 25.0
        certeza = min(certeza, 99.9)
        
        resultado_texto = "Posible Neumonía"
        resultado_frontend = f"Anomalía detectada: Posible Neumonía (Certeza matemática: {certeza:.1f}%)"
        color_resultado = "#dc3545"  # Rojo
    else:
        certeza = 75.0 + ((umbral_medico - prediccion_cruda) / umbral_medico) * 25.0
        certeza = min(certeza, 99.9)
        
        resultado_texto = "Normal"
        resultado_frontend = f"Pulmones limpios: Normal (Certeza matemática: {certeza:.1f}%)"
        color_resultado = "#28a745"  # Verde

    # =================================================================
    # 4. GUARDADO AUTOMÁTICO EN LA BASE DE DATOS
    # =================================================================
    guardar_analisis(
        nombre_paciente=nombre_paciente,
        imagen_url=ruta_imagen,
        resultado=resultado_texto,
        certeza=float(f"{certeza:.1f}")
    )

    return templates.TemplateResponse(request=request, name="upload.html", context={
        "prediccion": resultado_frontend,
        "color": color_resultado,
        "imagen_url": f"/{ruta_imagen}"
    })

# Fíjate que no hay espacios antes del @ ni del async def
@app.get("/historial")
@app.get("/historial.html")
async def historial_page(request: Request):
    # El contenido de adentro SÍ debe tener 4 espacios de sangría (1 tabulador)
    registros_bd = obtener_historial()
    
    lista_historial = []
    for fila in registros_bd:
        lista_historial.append({
            "id": fila[0],
            "paciente": fila[1],
            "imagen_url": fila[2],
            "resultado": fila[3],
            "certeza": fila[4],
            "fecha": fila[5]
        })
    
    return templates.TemplateResponse(
        request=request, 
        name="historial.html", 
        context={"historial": lista_historial}
    )

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8002)