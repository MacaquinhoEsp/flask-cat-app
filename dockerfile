# Imagen base
FROM python:3.12-alpine

# Crear carpeta de trabajo
WORKDIR /app

# Copiar requirements e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

# Crear usuario no root
RUN adduser -D flaskuser
USER flaskuser

# Exponer puerto
EXPOSE 5000

# Comando para ejecutar Flask
CMD ["python", "app.py"]
