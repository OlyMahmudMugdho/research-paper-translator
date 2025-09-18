from fastapi import FastAPI
from controllers.gemini_translation_controller import router as gemini_router

app = FastAPI()
app.include_router(gemini_router)
