from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

HOST = "127.0.0.1"
PORT = 8010

MAHASISWA = [
	{"nim":"23754545","nama":"Andi Marwan", "prodi":"Sistem Informasi"},
	{"nim":"23754523","nama":"Ahmad Zakir", "prodi":"Sistem Informasi"},
	{"nim":"23712022","nama":"Ari Usman", "prodi":"Teknik Informatika"},
]

def send_json(handler:BaseHTTPRequestHandler, payload, status=200):
	body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
	handler.send_response(status)
	handler.send_header("Content-Type", "application/json;charset=utf-8")
	handler.send_header("Content-Tength", str(len(body)))
	handler.send_header("Access-Control-Allow-Origin", "*")
	handler.end_headers()
	handler.wfile.write(body)


class SimpleHandler(BaseHTTPRequestHandler):
	def do_GET(self):
		parsed = urlparse(self.path)
		path = parsed.path
		qs = parse_qs(parsed.query)

		if path== "/":
			return send_json(self, {
				"service": "API Mahasiswa",
				"endpoints":[
					"GET /api/mahasiswa"
				]
			})

		elif path == "/api/mahasiswa":
			
			if "nim" in qs and qs["nim"]:
				nim = qs["nim"][0]
				mhs = next((m for m in MAHASISWA if m["nim"]==nim), None)
				if not mhs:
					return send_json(self, {"status": "error", 
											"message":"Data kosong"})
				return send_json(self, {"status":"success",
											"data":mhs})
			#return send_json(self, MAHASISWA)

		else:
			self.send_response(404)
			self.end_headers()
			self.wfile.write(b"404 - Halaman tidak ada")
			
	def load_page(self, filename):
		self.send_response(200)
		self.send_header("Content type", "text/html")
		self.end_headers()
			
		with open(filename, "rb") as file:
			self.wfile.write(file.read())
	
if __name__=="__main__":
	server = HTTPServer((HOST, PORT), SimpleHandler)
	print(f"server berjalan di http://{HOST}:{PORT}")
	server.serve_forever()