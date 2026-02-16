import requests
from odoo import http
from odoo.http import request


class LinkedInProfileOAuth2(http.Controller):

    @http.route("/linkedin/callback", type="http", auth="user", website=True)
    def linkedin_auth_callback(self, code=None, state=None, error=None, error_description=None, **kwargs):
        config_obj = request.env["linkedin.config"].search([('linkedin_state', '=', state)])

        try:
            access_token_url = "https://www.linkedin.com/oauth/v2/accessToken"
            params = {
                "grant_type": "authorization_code",
                "code": code,
                "client_id": config_obj.client_id,
                "client_secret": config_obj.client_secret,
                "redirect_uri": "http://localhost:8069/linkedin/callback",
            }

            access_token_data = requests.post(
                access_token_url,
                headers={'Content-Type': 'application/x-www-form-urlencoded'},
                params=params
            ).json()

            if access_token_data.get("access_token"):
                config_obj.write({
                    "auth_token": access_token_data.get("access_token"),
                    "state": "connected"
                })
                return request.render("linkedin_integration.linkedin_success", {})

        except Exception as e:
            if config_obj:
                config_obj.write({"state": "error"})

        return request.render("linkedin_integration.linkedin_failed", {
            'error': error,
            'error_description': error_description
        })
