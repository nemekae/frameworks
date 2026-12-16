from importlib import import_module
from typing import Any

from fastapi import FastAPI, HTTPException, status  # pyright: ignore[reportMissingImports]  # type: ignore[import-not-found]

try:
    add_scalar_reference = import_module("scalar_fastapi").add_scalar_reference
except ImportError:
    add_scalar_reference = None

# Import the validation Schema
from .schemas import BaseShipment, ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentUpdate  # noqa: I001

#Instantiate the app server
app = FastAPI()

# import the database
from .database import shipments


@app.get("/shipment/latest")
def get_latest_shipment():
    id = max(shipments.keys())
    return shipments[id]

#path parameter;
@app.get("/shipment/{id}")
def get_shipment(id: int) -> BaseShipment:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id is not valid"
        )
    return shipments[id]

#query parameter:
@app.get("/shipment", response_model=ShipmentRead) # this response model is used to loosely validate response
def query_shipment(id: int | None = None) -> BaseShipment:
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
        # "content": shipment.content,
        # "weight": shipment.weight,
        # "status": "placed",

        # Using model_dump() to convert the Pydantic model to a dictionary
        **shipment.model_dump(),
        "status": "placed"
    }
    
    return {id: shipments[id]}

#Update all existing fields
@app.put("/")
def update_shipment(id: int, body: dict[str, ShipmentStatus]) -> dict[str, Any]:
    shipments[id].update(body)
    return shipments[id]

#To update selected fields
@app.patch("/", response_model=ShipmentRead)
def patch_shipment(id: int, body: ShipmentUpdate):

    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Given id is not valid"
        )
    shipment = shipments[id]
    # Update only the fields that were provided.
    shipment.update(body.model_dump)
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
