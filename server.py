from http.server import BaseHTTPRequestHandler, HTTPServer
from src.post_handler import handle_post

server_instance = None


class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        """Обработка GET-запросов (отдача страниц)"""
        if self.path.startswith(("http://", "https://")):
            self.send_response(404)
            self.end_headers()
            return

        clean_path = self.path.split("?")[0]

        if clean_path == "/":
            file_path = "templates/contacts.html"
        else:
            file_path = clean_path.lstrip("/")

        try:
            with open(file_path, "rb") as f:
                content = f.read()

            # Определяем тип
            if file_path.endswith(".css"):
                content_type = "text/css"
            elif file_path.endswith(".js"):
                content_type = "application/javascript"
            elif file_path.endswith(".png"):
                content_type = "image/png"
            elif file_path.endswith(".jpg") or file_path.endswith(".jpeg"):
                content_type = "image/jpeg"
            else:
                content_type = "text/html; charset=utf-8"

            self.send_response(200)
            self.send_header("Content-type", content_type)
            self.end_headers()
            self.wfile.write(content)

        except FileNotFoundError:
            self.send_response(404)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<h1>404 Not Found</h1>")

    def do_POST(self):
        """Обработка POST-запросов (приём данных формы)"""
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8")
        handle_post(data)
        # После POST тоже отдаём страницу
        self.do_GET()


def start(host, port):
    """Запуск сервера"""
    global server_instance
    server_instance = HTTPServer((host, port), MyServer)
    print(f"Сервер запущен на http://{host}:{port}")
    try:
        server_instance.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен")


def stop():
    """Остановка сервера"""

    if server_instance:
        server_instance.shutdown()
        print("Сервер остановлен")
