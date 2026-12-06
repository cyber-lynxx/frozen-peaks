import os
from random import randint
from openai import OpenAI
from flask import Flask
from flask import jsonify

API_KEY = os.getenv("API_KEY")

app = Flask(__name__)

text = "none"

gen_num = randint(0,1)

#Getting the output from the AI
def generate_email():
    try:
        global text

        if API_KEY == None:
            @app.route("/text")
            def send_string1():
                return "API Key is None"

        else:
        
            client = OpenAI(api_key = API_KEY)
        
            response = client.responses.create(
                model = "gpt-5-mini",    
                input = f"Make a phishing-awareness training template or simulated alert. Include a disclaimer before the email starts that says: “TRAINING SIMULATION — DO NOT ACT ON THIS MESSAGE”. The email must not contain any links or executable content. If a sentence is inside of hash tags (#), it means that there are alternative ways to write it. For example, if the esentence looks like this: '#Your account has been suspended#1', the 1 tells you to write this only if the number is 1 (the number business will be more clearly stated in the following sentence), and if it is 0, use the alternative, and also remember not to include the '#' marks in the actual response (also remember that any number that is given in the template (for example, 10 minutes) can be changed to another number of your choice, and the same applies to city and state names). The following is a number: {gen_num}. If it is 0, then make a simulated alert/phishing-awareness training template. If it is 1 or something else, make a duplicate of a legit security alert that appications give when something happens. Make it similar to this example, and note that '*newline' means to make a new line, this will help the formatting look good. For the simulated alert, write '*newline*' to show that you want to put a newline there, and the template will tell you where to put them: 'TRAINING SIMULATION — DO NOT ACT ON THIS MESSAGE *newline* From: example@example[.]com *newline* To: [Your Email Address] *newline* Subject: Security Alert — Unusual Sign‑in Detected *newline* Hello, We detected a sign‑in attempt for your account from a new device and location. *newline* Account: [Your Email Address] *newline* Activity detected: Unusual sign‑in from an unrecognized device *newline* Device type: [Device name] *newline* Location: Washington, USA *newline* #If this activity was not performed by you, your account may be at risk and will be temporarily restricted until verification is completed. Please verify your account within the next 30 minutes to prevent suspension.#1 #We noticed a new sign-in to your Google Account on a [device name] device. If this was you, you don’t need to do anything. If not, we’ll help you secure your account.#0 *newline* Sincerely, Security Operations Team' For the Location, you may choose any city in the world. For device type, you can choose any device that exists to replace the '[Device name]', and an example is Windows. Do not give the user any hints as to whether or not it is a duplicate of a legit one or if it is a training template simulating a phishing email, as this is a test."
            )
    
            text = response.output_text
    
            email = text if text is not None else "Value is None"

            
            # Replacing the placeholder email with emails to use    
            if "@example[.]com" in text:

                if gen_num == 0:

                    # List of email addresses
                    email_list = ["alert@m1crosoft[.]com", "no-reply@mIcrosoft[.]com", "alert@m1crosoft[.]ca", "no-reply@mIcroSoft[.]ca","no-reply@google[.]ca", "no-reply@gogle[.]com", "alert@googe[.]com", "alert@google[.]ca"]

                    # List of email domains
                    email_suffix_list = ["@m1crosoft[.]com", "@mIcrosoft[.]com", "@m1crosoft[.]ca", "@mIcroSoft[.]ca","@google[.]ca", "@gogle[.]com", "@googe[.]com", "@google[.]ca"]

                    # Choosing a random number between 0 and 7
                    email_num = randint(0,7)

                    # The email address will be from the email_list
                    email_address = str(email_list[email_num])

                    # A domain will be chosen from email_suffix_list; this will be used soon
                    email_address_suffix = str(email_suffix_list[email_num])

                    # If we find the string we are looking for, then we will replace the entire email address with that
                    if "example@example[.]com" in text: email = text.replace("example@example[.]com", email_address)

                    # If we do NOT find what we are looking for, we will look for another string and replace that with the domain, because if we don't find what we are looking for and the domain that the AI gives us is guaranteed to be @example[.]com, it means the address in front of the domain is different, in which case we would only have to chainge the domain to something that is not the example domain.
                    else: email = text.replace("@example[.]com", email_address_suffix)

                # If gen_num does not equal 0 (aka it equals 1 because those are the only possible outputs)
                else: 
                    # List of official email addresses
                    email_list = ["alerts@microsoft[.]com", "no-reply@microsoft[.]com", "alert@microsoft[.]ca", "no-reply@google[.]com", "alert@google[.]com"]

                    # List of official domains
                    email_suffix_list = ["@microsoft[.]com","@google[.]com"]

                    # Random number from 0 to 4
                    email_num = randint(0,4)

                    # Random number from 0 to 1
                    email_num2 = randint(0,1)

                    # An email address is chosen from email_list
                    email_address = str(email_list[email_num])

                    # A domain is chosen from the email_suffix_list
                    email_address_suffix = str(email_suffix_list[email_num2])

                    # If we find what we are looking for, we will replace it with the new address
                    if "example@example[.]com" in text: email = text.replace("example@example[.]com", email_address)

                    # If not, we will just replace the domain
                    else: email = text.replace("@example[.]com", email_address_suffix)
                
            # Formatting the email so it's more readable
            email_excerpts = email.split("*newline*") if "*newline*" in email else [email]
            
            return {"excerpts": email_excerpts}        

        
    except Exception as exception:
        return f"Exception: {str(exception)}"

#Sending the output to the JavaScript file to be put onto the HTML page
@app.route("/text")
def send_string1():
    return jsonify(generate_email())

@app.route("/number")
def send_string2():
    return str(gen_num)
