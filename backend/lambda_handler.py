"""Adaptador para correr la misma app FastAPI (sin cambios) dentro de AWS
Lambda. Mangum traduce el evento de Lambda (via Function URL) a una
peticion ASGI normal y la respuesta de vuelta -- no se reimplementa nada
de la logica de la app aca, solo se expone."""

from mangum import Mangum

from app.main import app, inicializar_base

# La verificacion de MongoDB y los indices corren una sola vez, al arranque
# en frio del contenedor de Lambda. Con lifespan="off" Mangum no vuelve a
# ejecutar el evento startup en cada invocacion (antes sumaba ~10 viajes a
# Atlas por peticion y cada pagina tardaba ~4 s).
inicializar_base()

handler = Mangum(app, lifespan="off")
