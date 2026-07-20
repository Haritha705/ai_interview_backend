import http.client
from pathlib import Path
import uuid

path = Path('test_upload.pdf')
if not path.exists():
    path.write_bytes(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R>>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1>>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R>>\nendobj\n4 0 obj\n<< /Length 44>>\nstream\nBT /F1 24 Tf 72 120 Td (Hello PDF) Tj ET\nendstream\nendobj\nxref\n0 5\n0000000000 65535 f \n0000000010 00000 n \n0000000056 00000 n \n0000000113 00000 n \n0000000204 00000 n \ntrailer<< /Root 1 0 R /Size 5>>\nstartxref\n272\n%%EOF")

boundary = '----WebKitFormBoundary' + uuid.uuid4().hex
body = []
body.append(f'--{boundary}\r\n'.encode())
body.append(b'Content-Disposition: form-data; name="file"; filename="test_upload.pdf"\r\n')
body.append(b'Content-Type: application/pdf\r\n\r\n')
body.append(path.read_bytes())
body.append(b'\r\n')
body.append(f'--{boundary}--\r\n'.encode())

conn = http.client.HTTPConnection('127.0.0.1', 8000, timeout=10)
conn.request('POST', '/upload', b''.join(body), {
    'Content-Type': f'multipart/form-data; boundary={boundary}'
})
resp = conn.getresponse()
print('STATUS', resp.status)
print(resp.read().decode('utf-8', errors='replace'))
