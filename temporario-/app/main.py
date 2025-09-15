from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.rss_controller import router as rss_router

app = FastAPI()

# Permite TODAS as origens durante o desenvolvimento.
# Lembre-se de mudar isso para uma lista específica em produção.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rss_router)

@app.get("/")
def root():
    return {"message": "API de RSS funcionando!"}