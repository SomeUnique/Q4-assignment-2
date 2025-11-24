from fastapi import FastAPI, HTTPException

app = FastAPI()

users = {
    "Minhal": {"pin": 2468, "balance": 50000},
    "osama": {"pin": 90428, "balance": 150000},
    "areeba": {"pin": 22879, "balance": 350000},
}

@app.get("/")
def read_root():
    return {"message": "Bank API running"}

@app.post("/authentication")
def authenticate(name: str, pin_number: int):
    if name in users and users[name]["pin"] == pin_number:
        return {"name": name, "balance": users[name]["balance"]}
    else:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

@app.post("/deposit")
def deposit(name: str, amount: int):
    if name in users:
        users[name]["balance"] += amount
        return {"name": name, "balance": users[name]["balance"]}
    else:
        raise HTTPException(status_code=404, detail="User not found")

@app.post("/bank-transfer")
def bank_transfer(sender_name: str, sender_pin: int, recipient_name: str, amount: int):
    # Authenticate sender
    if sender_name not in users or users[sender_name]["pin"] != sender_pin:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

    # Check if sender has enough balance
    if users[sender_name]["balance"] < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    # Check if recipient exists
    if recipient_name not in users:
        raise HTTPException(status_code=404, detail="Recipient not found")

    # Perform the transfer
    users[sender_name]["balance"] -= amount
    users[recipient_name]["balance"] += amount

    return {
        "message": "Transfer successful",
        "sender_balance": users[sender_name]["balance"],
        "recipient_balance": users[recipient_name]["balance"],
    }