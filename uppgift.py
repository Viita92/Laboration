import requests
import json


website = "http://10.3.10.104:3000"

def get_flag():
   
        # Get the access token

        token_response = requests.post(
            f"{website}/api/token",
            headers={"accept": "application/json"}
        )
        
        token_data = token_response.json()
        
        # Extract token

        token = token_data.get('token')
        

                #Verify the token 

        verify_response = requests.post(
            f"{website}/api/verify",
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        verify_response.raise_for_status()
        
        verify_data = verify_response.json()
        
        secret = verify_data.get('secret')
        
        #Get the flag using the token and secret

        flag_response = requests.post(
            f"{website}/api/flag",
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            },
            json={"secret": secret}
        )
        flag_response.raise_for_status()
        
        flag_data = flag_response.json()
        
        # Display the flag
        print(json.dumps(flag_data, indent=2))
        

if __name__ == "__main__":
    get_flag()