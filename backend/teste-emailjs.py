import requests, os
payload = {
  "service_id": "service_e0ikenp",
  "template_id": "template_nufqazi",
  "user_id": "Jwl5C58dg568Qdylf",
  "accessToken": "SIkR1aQszUsvwwfCleuTY",
  "template_params": {
    "to_email": "wilson.de.souza.junior@gmail.com",
    "subject": "Teste",
    "message": "Teste via API"
  }
}
r = requests.post("https://api.emailjs.com/api/v1.0/email/send", json=payload)
print(r.status_code, r.text)