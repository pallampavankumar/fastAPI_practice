from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
# from custom_log import log
from schemas import ProductBase
router=APIRouter(
    prefix='/templates',
    tags=['templates']
)

templates = Jinja2Templates(directory="templates")

@router.post('/products/{id}',response_class=HTMLResponse)
def get_product(id:str,product:ProductBase,request: Request):
    return templates.TemplateResponse("product.html", {"request": request, "id": id,"title":product.title, "description": product.description,"price":product.price})

# def log_template_call(message:str):
#     log("MyAPI",message)