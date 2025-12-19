import requests
from bs4 import BeautifulSoup
import time

URL = "https://www.gsa-spark.com/speedtest/4205d76a-0727-42fb-a993-0eaf51d5be25"

def solve_challenge():
    session = requests.Session()
    
    print("--- STARTING SPEED TEST ---")
    
    # 1. Initial Fetch (Only done once!)
    response = session.get(URL)
    
    round_count = 1

    while True:
        # 2. Parse the HTML (Use the response from the previous loop)
        soup = BeautifulSoup(response.text, "html.parser")
        
        # --- VICTORY CHECK ---
        # If the page contains the flag format, we are done!
        page_text = soup.get_text()
        if "GSA{" in page_text:
            print("\n\n===================================")
            print("VICTORY! FLAG FOUND:")
            print("===================================")
            # Find the specific flag string usually
            print(page_text) 
            break

        # 3. Check for problem elements
        num1_tag = soup.find("span", id="number1")
        num2_tag = soup.find("span", id="number2")
        
        if not num1_tag or not num2_tag:
            print("--- Elements missing (Possible Failure or End) ---")
            print(soup.prettify()[:500]) # Print HTML to debug
            break
            
        # 4. Solve Math
        try:
            val1 = int(num1_tag.text)
            val2 = int(num2_tag.text)
            operator_tag = soup.find("span", id="plus") # Sometimes ID changes to 'minus' etc
            
            # If id="plus" is hardcoded in HTML but text is "-", handle it:
            operator_char = operator_tag.text.strip() if operator_tag else "+"
            
            if operator_char == "+":
                answer = val1 + val2
            elif operator_char == "-":
                answer = val1 - val2
            elif operator_char == "*":
                answer = val1 * val2
            elif operator_char == "/":
                answer = int(val1 / val2) # integer division usually
            else:
                answer = val1 + val2

            print(f"Round {round_count}: {val1} {operator_char} {val2} = {answer}")
            
        except Exception as e:
            print(f"Error calculating: {e}")
            break

        # 5. Extract Token
        token_input = soup.find("input", {"name": "__RequestVerificationToken"})
        if not token_input:
            print("Token missing!")
            break
        token = token_input.get("value")

        # 6. Submit
        payload = {
            "answer": answer,
            "__RequestVerificationToken": token
        }
        
        # CRITICAL CHANGE: Update 'response' with the result of the POST
        # Do not do session.get() again!
        response = session.post(URL, data=payload)
        
        if response.status_code != 200:
            print(f"Server rejected answer. Code: {response.status_code}")
            break
            
        round_count += 1

if __name__ == "__main__":
    solve_challenge()