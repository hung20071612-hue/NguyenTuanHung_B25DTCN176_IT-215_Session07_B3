from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel,Field

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []

app = FastAPI()
class orderRequest(BaseModel):
    id: int = Field(...,)
    stock: int = Field(...,gt = 0)

@app.post("/orders" , response_model= orderRequest, status_code = status.HTTP_201_CREATED )
def add_order(order : orderRequest):
    for p in products_db:
        if p["id"] == order.id:
            if order.stock > p["stock"]:
                raise HTTPException(
            status_code= 400,
            detail="Sản phẩm không đủ số lượng trong kho"
            )
            p["stock"] -= order.stock
            new_order = order.model_dump()
            orders_db.append(new_order)
            return new_order
    raise  HTTPException(status_code=404,detail="Không tìm thấy sản phẩm")

    


