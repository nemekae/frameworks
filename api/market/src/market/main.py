from importlib import import_module
from typing import Any

from fastapi import FastAPI, HTTPException, status

try:
    add_scalar_reference = import_module("scalar_fastapi").add_scalar_reference
except ImportError:
    add_scalar_reference = None

# Import the validation Schema
from .schemas import Shipment, ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentUpdate

#Instantiate the app server
app = FastAPI()

shipments = {
    1000: {
        "weight": .6,
        "content": "wooden table",
        "status": "in transit"
    },
    1001: {
        "weight": 1.2,
        "content": "ceramic vase",
        "status": "processing"
    },
    1002: {
        "weight": 3.5,
        "content": "office chair",
        "status": "shipped"
    },
    1003: {
        "weight": .8,
        "content": "desk lamp",
        "status": "delivered"
    },
    1004: {
        "weight": 2.1,
        "content": "coffee machine",
        "status": "in transit"
    },
    1005: {
        "weight": .4,
        "content": "notebook set",
        "status": "processing"
    },
    1006: {
        "weight": 5.7,
        "content": "bookshelf",
        "status": "shipped"
    },
    1007: {
        "weight": 1.6,
        "content": "glass cookware set",
        "status": "in transit"
    },
    1008: {
        "weight": 2.8,
        "content": "floor mirror",
        "status": "delivered"
    },
    1009: {
        "weight": .9,
        "content": "wireless keyboard",
        "status": "processing"
    }
}

@app.get("/shipment/latest")
def get_latest_shipment():
    id = max(shipments.keys())
    return shipments[id]

#path parameter;
@app.get("/shipment/{id}")
def get_shipment(id: int) -> dict[str, Any]:
    if id not in shipments:
        return {"Error" : "check id, given id does not exist!"}
    return shipments[id]

#query parameter:
@app.get("shipment", response_model=ShipmentRead) # this response model is used to loosely validate response
def query_shipment(id: int | None = None) -> Shipment:
    # If an id is not given
    if not id:
        latest = max(shipments.keys())
        return shipments[latest]
    # If the wrong id is provided
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id is not valid"
        )
    # if the right id is provided
    shipment = shipments[id]
    return shipment

#Create a new shipment
@app.post("/shipment")
def post_shipment(shipment: ShipmentCreate) -> dict[int, dict[str, Any]]:
    # Create and assign shipment a new id
    id = max(shipments.keys()) + 1
    shipments[id] = {
        "content": shipment.content,
        "weight": shipment.weight,
        "status": "placed",
    }
    
    return {id: shipments[id]}

#Update all existing fields
@app.put("/")
def update_shipment(id: int, body: dict[str, ShipmentStatus]) -> dict[str, Any]:
    shipments[id].update(body)
    return shipments[id]

#To update selected fields
@app.patch("/", response_model=ShipmentRead)
def patch_shipment(
    id: int, body: ShipmentUpdate) -> dict[str, Any]:

    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id is not valid"
        )
    shipment = shipments[id]
    # Update only the fields that were provided.
    shipment.update(body)
    # Update the database records
    shipments[id] = shipment
    # Return the result
    return shipment

# To delete shipment records
@app.delete("/")
def delete_shipments(id: int) -> dict[str, str]:
    shipments.pop(id)
    return {"detail": f"shipmen with id #{id} has been deleted successfully"}

# Add Scalar documentation
if add_scalar_reference is not None:
    add_scalar_reference(app)
