from odoo import fields, models
import requests

class LinkedInPost(models.Model):
    _name = "linkedin.post"
    _description = "Linkedin Post Model"

    name = fields.Char(string="Post Name", required=True)
    config_id = fields.Many2one(comodel_name="linkedin.config", required=True)
    content = fields.Text(string="Content", required=True)
    state = fields.Selection(selection=[
        ("draft", "Draft"),
        ("posted", "Posted"),
        ("failed", "Failed"),
    ], default="draft")

    def post_linkedin(self):
        """Publishes the content to LinkedIn."""
        url = "https://api.linkedin.com/v2/ugcPosts"
        headers = {
            "Authorization": f"Bearer {self.config_id.auth_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }
        params = {
            "author": f"urn:li:person:{self.config_id.linkedin_user}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {"text": self.content.replace("\n","")},
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        post_response = requests.post(url, headers=headers, json=params)
        print(post_response, post_response.json())
        if post_response.status_code == 201:
            self.state = "posted"
        else:
            self.state = "failed"
