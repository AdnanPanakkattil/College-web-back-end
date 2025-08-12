from rest_framework import renderers
import json


# renderer.py
class UserRenderer(renderers.JSONRenderer):
    charset = 'utf-8'
    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = ''
        if 'ErrorDetail' in str(data):
            # This will create a JSON string
            response = json.dumps({'errors': data}) 
        else:
            # This handles the success case
            response = json.dumps(data)
        
        # The original code had another json.dumps(data) here which is problematic.
        
        return response