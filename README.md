# WorkOS SSO Flask Application

A Flask application demonstrating Single Sign-On authentication using WorkOS Test Provider.

## Assignment Completion

This application demonstrates:
-  SSO authentication via WorkOS Test Provider
-  Display user's **first name** from identity provider
-  Display user's **last name** from identity provider
-  Display **organization ID** from WorkOS
-  **Bonus:** Display organization name (via additional GET request)

---

## Demo Video

**Watch the demo:** [Insert your video link here]

The video demonstrates:
1. Running the Flask application locally
2. Clicking "Sign in with Test Provider"
3. Authenticating via WorkOS Test Provider
4. Successfully displaying first name, last name, and organization ID

---

## How to Run the App Locally

### Prerequisites
- Python 3.6+
- WorkOS account (free at https://workos.com)

### Step 1: Clone the Repository
```bash
git clone https://github.com/kay94/workos-sso-demo.git
cd workos-sso-demo
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv env
source env/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Get WorkOS Credentials

1. Go to https://dashboard.workos.com
2. Sign up or log in
3. Copy your **API Key** from "API Keys" page (starts with `sk_test_`)
4. Copy your **Client ID** from "Configuration" page (starts with `client_`)

### Step 5: Create .env File

Create a file named `.env` in the project root:
```bash
touch .env
nano .env
```

Add your credentials:
```
WORKOS_API_KEY=your_api_key_here
WORKOS_CLIENT_ID=your_client_id_here
APP_SECRET_KEY=any-random-string
```

**Important:** Replace `your_api_key_here` and `your_client_id_here` with your actual WorkOS credentials.

Save and exit: `CTRL + X`, `Y`, `Enter`

### Step 6: Load Environment Variables
```bash
source .env
```

Verify:
```bash
echo $WORKOS_API_KEY
echo $WORKOS_CLIENT_ID
```

### Step 7: Configure Test Organization

The app is already configured to use the Test Organization (`org_test_idp`). No changes needed!

### Step 8: Add Redirect URI to WorkOS Dashboard

1. Go to https://dashboard.workos.com/redirects
2. Make sure you're in **Staging** environment
3. Add redirect URI: `http://localhost:5000/auth/callback`
4. Save

### Step 9: Run the Application
```bash
flask run
```

The app will start at http://localhost:5000

**macOS Monterey users:** If port 5000 is unavailable:
```bash
flask run -p 5001
```

---

## Using the Application

### Step 1: Open the App

Navigate to http://localhost:5000 in your browser

### Step 2: Click Login

Click **"Sign in with Test Provider (SAML)"**

### Step 3: Fill in Test User Info

On the WorkOS Test Provider page, fill in:
- **First Name:** Your first name
- **Last Name:** Your last name  
- **Email:** Must use `@example.com` domain (e.g., `test@example.com`)

**Note:** `example.com` is a testing domain - you don't need a real email address.

### Step 4: View Your Profile

After submitting, you'll see a page displaying:
-  Your **first name** from the identity provider
-  Your **last name** from the identity provider
-  **Organization ID** from WorkOS
-  **Organization name** (bonus feature)
- Complete profile data in JSON format

---

## Application Flow

1. User clicks "Sign in with Test Provider"
2. App generates WorkOS authorization URL with Test Organization ID
3. User is redirected to WorkOS Test Provider
4. User enters first name, last name, and email
5. WorkOS redirects back with authorization code
6. App exchanges code for user profile
7. App makes additional GET request to fetch organization name
8. Profile page displays all user information

---

## Project Structure
```
workos-sso-demo/
├── app.py                      # Main Flask application
├── templates/
│   ├── login.html              # Login page
│   └── login_successful.html   # Profile display page
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not in repo)
├── .gitignore                  # Ignores .env and other files
└── README.md                   # This file
```

---

## Key Features Implemented

### SSO Authentication
The app uses WorkOS SSO API to authenticate users via the Test Provider:
```python
authorization_url = workos_client.sso.get_authorization_url(
    redirect_uri=redirect_uri, 
    organization_id=CUSTOMER_ORGANIZATION_ID
)
```

### Profile Display
After authentication, the app displays user information from the identity provider:
```python
profile = workos_client.sso.get_profile_and_token(code).profile
session["first_name"] = profile.first_name
session["last_name"] = profile.last_name
```

### Bonus: Organization Name
The app makes an additional GET request to fetch the organization name:
```python
org = workos_client.organizations.get_organization(profile.organization_id)
org_name = org.name
```

---

## Troubleshooting

### "ValueError: WorkOS API key must be provided"
```bash
source .env
echo $WORKOS_API_KEY
```
If nothing prints, your `.env` file is not configured correctly.

### 403 Forbidden Error
- Verify `http://localhost:5000/auth/callback` is in WorkOS Dashboard → Redirects
- Ensure you're in **Staging** environment (not Production)

### "Profile does not belong to target Organization"
- Use `@example.com` email domain only
- Example: `test@example.com`, NOT `test@gmail.com`

### Port Already in Use
```bash
flask run -p 5001
```
Then update redirect URI to `http://localhost:5001/auth/callback`

---

## Security Notes

 **Important:**
- `.env` file is NOT committed to version control (contains sensitive API keys)
- Never hardcode API keys in source code
- Use environment variables for all credentials
- Use HTTPS redirect URIs in production

---

## Resources

- **WorkOS Dashboard:** https://dashboard.workos.com
- **WorkOS SSO Documentation:** https://workos.com/docs/sso
- **Test Provider Guide:** https://workos.com/docs/sso/test-sso
- **Support:** support@workos.com

---

**Author:** Khadija Young  
**Date:** November 2025  
**Assignment:** WorkOS SSO Implementation# python-flask-sso-example

