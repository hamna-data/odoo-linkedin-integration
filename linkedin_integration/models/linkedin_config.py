import secrets
import urllib.parse
import requests
from odoo import fields, models


class LinkedInConfig(models.Model):
    _name = "linkedin.config"
    _description = "Linkedin Configuration Model"

    name = fields.Char(string="Config Name", required=True)
    client_id = fields.Char(string="Client ID", required=True)
    client_secret = fields.Char(string="Client Secret", required=True)
    state = fields.Selection(selection=[
        ("not_connected", "Not Connected"),
        ("connected", "Connected"),
        ("error", "Error"),
    ], default="not_connected")
    active = fields.Boolean(string="Active", default=True)
    oauth_scopes = fields.Char(
        string="Oauth Scopes",
        default="openid,profile,email,w_member_social"
    )
    linkedin_user = fields.Char(string="LinkedIn User")
    auth_token = fields.Char(string="Auth Token")
    linkedin_state = fields.Char(string="LinkedIn State", default="")

    def action_authorize_linkedin(self):
        state = secrets.token_urlsafe(32)
        self.linkedin_state = state
        url = "https://www.linkedin.com/oauth/v2/authorization"
        params = {
            "response_type": "code",
            "state": state,
            "client_id": self.client_id,
            "redirect_uri": "http://localhost:8069/linkedin/callback",
            "scope": self.oauth_scopes
        }
        return {
            "type": "ir.actions.act_url",
            "url": f"{url}?{urllib.parse.urlencode(params)}",
            "target": "new"
        }

    def get_linkedin_user_detail(self):
        """Fetches profile details to get the author ID for posts."""
        url = "https://api.linkedin.com/v2/userinfo"
        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json"
        }
        user_response = requests.get(url, headers=headers).json()
        self.linkedin_user = user_response.get('sub')  # Extract unique ID
        print(user_response)
