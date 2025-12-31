import time
from typing import List, Optional
from fastapi import APIRouter, Cookie, Form, Header, Response
from fastapi.responses import HTMLResponse, PlainTextResponse

router = APIRouter(
    prefix='/products',
    tags=['products']
)

products=["watch", "phone", "laptop"]

async def time_consuming_functionality():
    time.sleep(5)  # Simulating a time-consuming operation
    return "ok"

@router.post('/new')
def create_product(name: str=Form(...)):
    products.append(name)
    return products
@router.get('/all')
async def get_all_products():
    await time_consuming_functionality()
    # return products
    data=" ".join(products)
    response= Response(content=data, media_type="text/plain")
    response.set_cookie(key="test_cookie", value="test_cookie_value")
    return response

@router.get('/withheader')
def get_products(
   response: Response,
   custom_header: Optional[List[str]]=Header(None),
   test_cookie: Optional[str]=Cookie(None)
):
    if custom_header:
     response.headers['custom_response_header']=" ".join(custom_header)
    return {
        'data':products,
        'custom_header': custom_header,
        'my_cookie': test_cookie
    }


@router.get('/{id}', responses={
    200: {
        "content":{
            "text/html":{
                "example":"<div>product</div>"
            }
        },
        "description": "returns the html for an object"
    },
    404:{
        "content":{
            "text/html":{
                "example":"product not available"
            }
        },
        "description": "Returns the HTML for an object"
    }
})
def get_product(id:int):
    if id > len(products):
        out = "Product not available"
        return PlainTextResponse(content=out, media_type="text/plain")
    else:
        product=products[id]
        out = f"""
        <head>
           <style>
           .product{{
               width: 500px;
               height: 30px;
               border: 2px inset green;
               background-color:lightblue;
               text-align: center;
           }}
           </style>
        </head>
        <div class="product">{product}</div>
         """
        return HTMLResponse(content=out,media_type="text/html")