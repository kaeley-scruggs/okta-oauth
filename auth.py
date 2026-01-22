# https://developer.okta.com/docs/guides/device-authorization-grant/main/

import requests
import secrets

device_auth_endpoint = secrets.weave_okta_domain + "/oauth2/default/v1/device/authorize"
token_endpoint = secrets.weave_okta_domain + "/oauth2/default/v1/token"
revoke_url_endpoint = secrets.weave_okta_domain + "/oauth2/default/v1/revoke"

header = {
    "Accept": "application/json",
    "Content-Type": "application/x-www-form-urlencoded"
}


# 1. Request device authorization
def request_device_auth():
    device_auth_data = {
        'client_id': secrets.client_id,
        'scope': 'openid okta.users.read profile'
        # during testing read-only is granted.
        # scopes necessary: openid okta.users.manage, okta.users.read, profile
        # use space as dilineaters
    }
    device_auth_response = requests.get(url=device_auth_endpoint, headers=header, data=device_auth_data)



# 2. Use the device code to request the access, ID, and refresh tokens
def get_tokens(token):
    token_data = {
        'client_id': secrets.client_id,
        "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        "device_code": token,
    }
    tokens = requests.get(url=token_endpoint)


# 3.
def deactivate_user():
    pass




# 4. Revoke the token:
# The lifetime of an access token can be configured in access policies. If the client that issued the token
# is deactivated, the token is immediately and permanently invalidated. Reactivating the client doesn't make
# the token valid again.