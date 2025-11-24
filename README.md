Step-by-step guide 

Step: 1
Open Gemini-cli in your terminal
Command: gemini ( it is used to run gemini-cli )

Step: 2 
Make a file in Gemini CLI 

Step : 3
FastAPI Project Generating Method
Command:
Initialize a FastAPI project using UV.
Create a main.py file.
Add FastAPI instance-managed app.
Create a root endpoint "/" That returns {"message": "Bank API running"}.

Step: 4
Command:
Inside main.py, create an in-memory dictionary "users" like this:
users = {
    "Minhal": {"pin": 2468, "balance": 50000},
    "Osama": {"pin": 90428, "balance": 150000},
    "areeba": {"pin": 22879, "balance": 350000},
}

Step: 5 
/authentication Endpoint
Command:
Create a FastAPI endpoint /authentication.
Input: name, pin_number.
Verify that the user exists and the PIN matches.
Return the user name and bank_balance.
If invalid, return {"error": "Invalid Credentials"}.

Step: 6 
/deposit Endpoint
Command:
Create an endpoint/deposit.
Input: name, amount.
Find the user.  
Add the amount to the user's bank_balance.
Return update bank_balance.

Step: 7 
/bank-transfer Endpoint
Command:
Create an endpoint/bank-transfer.
Input:  sender_name, sender_pin recipient_name , amount.
Steps:
1. Authenticate sender.
2. Check if the sender has enough balance.
3. Subtract the amount from the sender.
4. Add the amount to the recipient.
5. Return a success message with both updated balances.
   
Step: 8 
Server Run Karna in VS Code and paste this command in the terminal
Command:
uv run uvicorn main: app --reload

Step: 9
Test Project
http://localhost:8000/docs
