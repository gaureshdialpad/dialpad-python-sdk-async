from .resource import DialpadResource

class OAuthAppsResource(DialpadResource):
  """OAuthAppsResource implements python bindings for the Dialpad API's oauth-apps
  endpoints.

  See https://developers.dialpad.com/reference/oauthappapi_toggleoauthapp for additional
  documentation.
  """
  _resource_path = ['oauth_apps']

  def toggle(self, oauth_app_id, enable, target_id=None, target_type=None):
    """Enables or disables an OAuth App for a given target or the API key's target.

    Args:
      oauth_app_id (str, required): The OAuth App's ID (client_id).
      enable (bool, required): Whether or not the OAuth app should be enabled.
      target_id (int, optional): The id of the target that the OAuth app should be toggled for.
      target_type (str, optional): The type of the target that the OAuth app should be toggled for.

    See Also:
      https://developers.dialpad.com/reference/oauthappapi_toggleoauthapp
    """
    data = dict(enable=enable)
    if target_id is not None:
      data['target_id'] = target_id
    if target_type is not None:
      data['target_type'] = target_type
    return self.request([oauth_app_id, 'toggle'], method='PATCH', data=data)
