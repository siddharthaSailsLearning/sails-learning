from flask import Flask, request, jsonify, abort
from flask_cors import CORS
import qrcode
from io import BytesIO
import base64


app = Flask(__name__)
CORS(app) # nginx proxies in compose; CORS kept for direct testing


# Create QR image from raw text bytes to preserve exact whitespace and newlines.
# We explicitly encode to UTF-8 bytes to ensure correct byte representation.


@app.route('/api/generate', methods=['POST'])
def generate_qr():
if not request.is_json:
return abort(400, description='Expected JSON payload')
data = request.get_json()
if 'text' not in data:
return abort(400, description='Missing "text" field')


text = data['text']
# Ensure it's a string
if text is None:
text = ''


# Build QR code with medium error correction for reliable scanning
qr = qrcode.QRCode(
version=None, # Let library determine best fit
error_correction=qrcode.constants.ERROR_CORRECT_M,
box_size=10,
border=4,
)


# Add raw bytes encoded in UTF-8 so that whitespace/newlines/tabs are preserved exactly.
qr.add_data(text.encode('utf-8'))
qr.make(fit=True)


img = qr.make_image(fill_color="black", back_color="white")


buffer = BytesIO()
img.save(buffer, format='PNG')
buffer.seek(0)
img_b64 = base64.b64encode(buffer.getvalue()).decode('ascii')


return jsonify({
'image_base64': img_b64,
'mime': 'image/png'
})




if __name__ == '__main__':
# For development only; in Docker we'll use gunicorn.
app.run(host='0.0.0.0', port=5000)