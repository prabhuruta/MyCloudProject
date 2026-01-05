import firebase_admin
from firebase_admin import credentials, db
import json
import os

# Read Firebase key from GitHub secret
firebase_key = json.loads(os.environ["FIREBASE_KEY"])

cred = credentials.Certificate(firebase_key)

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://myfirstproject-cfc1e-default-rtdb.europe-west1.firebasedatabase.app/"
})

ref = db.reference("input")
ref.push({"value": 85})

print("Data sent to Firebase using GitHub Actions")
