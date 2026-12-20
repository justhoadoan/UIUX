"""Display a temporary, local QR for the two demo artifacts. No directory serving."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from ipaddress import IPv4Address, IPv4Network
from threading import Thread
import io
import secrets
import subprocess
import time
import tkinter as tk
from tkinter import messagebox

ROOT = Path(__file__).resolve().parent / 'dist'
TTL = 600
PRIVATE = [IPv4Network(block) for block in ('192.168.0.0/16', '10.0.0.0/8', '172.16.0.0/12')]


def lan_ip():
    # Ignore virtual host-only adapters, link-local addresses and public gateways.
    query = """Get-CimInstance Win32_NetworkAdapterConfiguration -Filter 'IPEnabled=True' |
        Where-Object DefaultIPGateway |
        Sort-Object { $_.Description -notmatch 'Wi-Fi|Wireless|802.11' } |
        ForEach-Object { $_.IPAddress }"""
    result = subprocess.check_output(['powershell.exe', '-NoProfile', '-Command', query],
                                     timeout=12, text=True)
    for addr in result.splitlines():
        if '.' in addr and ':' not in addr and any(IPv4Address(addr) in net for net in PRIVATE):
            return addr
    raise RuntimeError('Hãy kết nối máy tính và điện thoại vào cùng Wi-Fi rồi mở lại công cụ.')


def make_server(host):
    token = '/' + secrets.token_urlsafe(18) + '/'
    apk = (ROOT / 'SoCho-Demo.apk').read_bytes()
    html = (ROOT / 'SoCho-Demo.html').read_bytes()
    intro = """<!doctype html><html lang="vi"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Sổ Chợ · Bản demo</title>
    <style>body{font:17px/1.5 system-ui;color:#153336;max-width:460px;margin:8vh auto;padding:22px}
    h1{font-size:38px;margin:16px 0 0}small{color:#396461}a{display:block;background:#06525c;color:white;
    font-weight:600;padding:16px;text-align:center;text-decoration:none;border-radius:14px;margin:15px 0}
    a+a{color:#06525c;background:#e7f3ef}</style>
    <small>SENAHIHI &nbsp; / &nbsp; IT4441E</small>
    <h1>Sổ Chợ 1.3</h1><p>Ứng dụng cài riêng với bản cũ. Dùng tệp JSON để chuyển sổ giữa hai bản.</p>
    <a href="SoCho-Demo.apk">Tải APK Android</a>
    <a href="demo">Mở thử trong trình duyệt</a>
    <p>Vào <b>Thêm</b> để chọn <b>Nhắc khách trả nợ</b>, <b>Đồng bộ và sao lưu</b> hoặc <b>Dữ liệu mẫu</b>.</p>
    <small>Chỉ dùng dữ liệu mẫu. Liên kết tạm hết hiệu lực khi đóng cửa sổ QR trên máy tính.</small></html>"""
    routes = {token: ('text/html; charset=utf-8', intro.encode()),
              token + 'demo': ('text/html; charset=utf-8', html),
              token + 'SoCho-Demo.apk': ('application/vnd.android.package-archive', apk)}

    class Demo(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in routes:
                self.send_error(404)
                return
            mime, data = routes[self.path]
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'no-referrer')
            if self.path.endswith('.apk'):
                self.send_header('Content-Disposition', 'attachment; filename="SoCho-Demo.apk"')
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(data)

        do_HEAD = do_GET

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer((host, 0), Demo)
    return server, f'http://{host}:{server.server_port}{token}'


def main():
    window = tk.Tk()
    window.withdraw()
    window.title('Sổ Chợ — Chuyển sang điện thoại')
    window.configure(bg='white', padx=28, pady=20)
    try:
        import segno
        server, url = make_server(lan_ip())
    except ImportError:
        messagebox.showerror('Thiếu thư viện QR', 'Chạy py -3 -m pip install segno==1.6.6 hoặc chép tệp APK trong dist bằng cáp USB.')
        return
    except (RuntimeError, OSError, subprocess.SubprocessError) as err:
        messagebox.showerror('Không mở được mã QR', f'{err}\nCó thể chép tệp APK trong dist bằng cáp USB.')
        return

    qr = io.BytesIO()
    segno.make_qr(url).save(qr, kind='png', scale=7)
    photo = tk.PhotoImage(data=qr.getvalue())
    fg = '#06525c'
    tk.Label(window, text='Sổ Chợ', font=('Segoe UI', 21, 'bold'), bg='white', fg=fg).pack()
    tk.Label(window, text='Kết nối cùng Wi-Fi rồi dùng camera điện thoại quét mã.',
             font=('Segoe UI', 11), bg='white').pack()
    tk.Label(window, image=photo, bg='white').pack()
    countdown = tk.Label(window, font=('Segoe UI', 11, 'bold'), bg='white', fg=fg)
    countdown.pack()
    tk.Label(window, text='Giữ cửa sổ này đến khi tải xong. Chỉ chia sẻ mã với người cần bản demo.',
             font=('Segoe UI', 10), bg='white', pady=8).pack()
    tk.Button(window, text='Dừng chia sẻ', command=window.destroy, font=('Segoe UI', 11),
              bg=fg, fg='white', relief='flat', padx=20, pady=8).pack()
    end = time.monotonic() + TTL

    def update():
        left = int(end - time.monotonic())
        if left <= 0:
            window.destroy()
            return
        countdown.configure(text=f'Mã còn hiệu lực trong {left // 60:02d}:{left % 60:02d}')
        window.after(1000, update)

    window.deiconify()
    with server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            update()
            window.mainloop()
        finally:
            server.shutdown()


if __name__ == '__main__':
    main()
