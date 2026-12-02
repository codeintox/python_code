from flask import Flask
import requests
from requests.auth import HTTPBasicAuth
import json

app = Flask(__name__)

@app.route('/create_jira', methods=['POST'])
def jira_issue():

    # Ensure this ends with /issue
    url = "https://somedev.atlassian.net/rest/api/3/issue"

    # Insert your active Jira API token here
    API_T = "ATATT3xFfGF0cueTLA2vj3nkAUFKT-CrZ0ebojhvByetqABxq8jkS5rLSJoyH58Y7FGXK-pWcIVT21feAqwFrr4pdXIrUE4v9SIHu5I2WG-0pDqL6InYFHD565c1j19UpTdR9AFPzR6YeQgCcgpND9CWne9-u7b0A7YEa90FHo-565-a1SFoMz4=6592AB00"

    auth = HTTPBasicAuth("acharjeesomenath@gmail.com", API_T)

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }   

    payload = json.dumps({
        "fields": {
            "project": {
                "key": "MYP"
            },
            "issuetype": {
                "name": "Bug"
            },
            "summary": "Main order flow broken",
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": "Order entry fails when selecting supplier."
                            }
                        ]
                    }
                ]
            }
        },
     "update": {}
    })

    response = requests.request(
    "POST",
    url,
    data=payload,
    headers=headers,
    auth=auth
    )
    
    print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))
   
    app.run(host='0.0.0.0', port='5000')
jira_issue()
