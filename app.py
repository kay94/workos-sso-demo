import json
import os
from flask import Flask, session, redirect, render_template, request, url_for
import workos

# Flask Setup
app = Flask(__name__)
app.secret_key = os.getenv('APP_SECRET_KEY')

# WorkOS Setup
workos_client = workos.WorkOSClient(
    api_key=os.getenv('WORKOS_API_KEY'),
    client_id=os.getenv('WORKOS_CLIENT_ID')
)

# Enter Organization ID here
CUSTOMER_ORGANIZATION_ID = "org_test_idp"

def to_pretty_json(value):
    return json.dumps(value, sort_keys=True, indent=4)

app.jinja_env.filters["tojson_pretty"] = to_pretty_json

@app.route("/")
def login():
    try:
        return render_template(
            "login_successful.html",
            first_name=session["first_name"],
            raw_profile=session["raw_profile"],
            organization_name=session.get("organization_name", "N/A"),
        )
    except KeyError:
        return render_template("login.html")

@app.route("/auth", methods=["POST"])
def auth():
    login_type = request.form.get("login_method")
    
    if login_type not in ("saml", "GoogleOAuth", "MicrosoftOAuth"):
        return redirect("/")
    
    redirect_uri = url_for("auth_callback", _external=True)
    
    if login_type == "saml":
        authorization_url = workos_client.sso.get_authorization_url(
            redirect_uri=redirect_uri, 
            organization_id=CUSTOMER_ORGANIZATION_ID
        )
    else:
        authorization_url = workos_client.sso.get_authorization_url(
            redirect_uri=redirect_uri, 
            provider=login_type
        )
    
    return redirect(authorization_url)

@app.route("/auth/callback")
def auth_callback():
    code = request.args.get("code")
    
    if code is None:
        return redirect("/")
    
    profile = workos_client.sso.get_profile_and_token(code).profile
    
    # Bonus: Fetch organization name with GET request
    try:
        org = workos_client.organizations.get_organization(profile.organization_id)
        org_name = org.name
    except:
        org_name = "Unknown Organization"
    
    session["first_name"] = profile.first_name
    session["raw_profile"] = profile.dict()
    session["session_id"] = profile.id
    session["organization_name"] = org_name
    
    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == '__main__':
    app.run(debug=True, port=5000)
