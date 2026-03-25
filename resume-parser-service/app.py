from fastapi import FastAPI,File,UploadFile,Form
from routers.resumeRouter import resumeRouter
app=FastAPI()
app.include_router(resumeRouter,responses={404:{"message":"Not found"}})
