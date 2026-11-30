
import http.server
import socketserver
import platform
import socket

PORT = 8000


class MyHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):

        hostname = socket.gethostname()
        system = platform.system()
        processor = platform.processor()
        architecture = platform.machine()
        version = platform.version()
        python_version = platform.python_version()

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Laptop Configuration</title>

            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background-color: #eac9ef;
                    margin: 0;
                    padding: 20px;
                }}

                h1 {{
                    text-align: center;
                    color: purple;
                    font-size: 38px;
                }}

                h2 {{
                    text-align: center;
                    color: #e91e8f;
                    margin-top: 30px;
                }}

                table {{
                    width: 80%;
                    margin: 25px auto;
                    border-collapse: collapse;
                    background-color: white;
                }}

                td {{
                    border: 2px solid purple;
                    padding: 15px;
                    font-size: 18px;
                }}

                td:first-child {{
                    background-color: #dba1df;
                    font-weight: bold;
                    width: 35%;
                }}

                tr:hover {{
                    background-color: #fce4ec;
                }}

                .footer {{
                    text-align: center;
                    color: purple;
                    margin-top: 30px;
                    font-weight: bold;
                    font-size: 18px;
                }}
            </style>
        </head>

        <body>

            <h1>LAPTOP CONFIGURATION</h1>

            <h2>Device Information</h2>

            <table>
                <tr>
                    <td>Device Name</td>
                    <td>{hostname}</td>
                </tr>

                <tr>
                    <td>Operating System</td>
                    <td>{system}</td>
                </tr>

                <tr>
                    <td>Processor</td>
                    <td>{processor}</td>
                </tr>

                <tr>
                    <td>Architecture</td>
                    <td>{architecture}</td>
                </tr>

                <tr>
                    <td>System Version</td>
                    <td>{version}</td>
                </tr>

                <tr>
                    <td>Python Version</td>
                    <td>{python_version}</td>
                </tr>
            </table>

            <div class="footer">
                <p>My Python Web Server</p>
                <p>Thank You!</p>
            </div>

        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


with socketserver.TCPServer(("127.0.0.1", PORT), MyHandler) as server:

    print("Server started successfully!")
    print("Open http://127.0.0.1:8000 in your browser")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
