#!/usr/bin/env python3
"""把 docs/ 起成一个静态服务，给 HiAgent 等云端智能体当模板接口用。

零依赖，只用标准库。默认带 CORS，.json 用 application/json 返回，
保证插件导入器和模型都能正确解析。

    python scripts/serve_api.py                 # http://0.0.0.0:8080
    python scripts/serve_api.py --port 9000
    python scripts/serve_api.py --dir docs --port 8080

验证：
    curl http://127.0.0.1:8080/api/index.json
    curl http://127.0.0.1:8080/api/t/warm_story/index.json

上线到自己服务器时，把 docs/ 目录整体拷过去用 nginx 静态托管即可：
    location /gzh/ { alias /var/www/gzh-docs/; charset utf-8; }
然后重生成链接前缀：
    GZH_PAGES_BASE=https://your-domain/gzh python scripts/template_import.py api
"""
import argparse
import functools
import http.server
import os
import socket
import socketserver
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        '.json': 'application/json; charset=utf-8',
        '.html': 'text/html; charset=utf-8',
        '.md': 'text/plain; charset=utf-8',
        '.yaml': 'text/yaml; charset=utf-8',
    }

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write('  %s %s\n' % (self.address_string(), fmt % args))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default=os.path.join(SKILL, 'docs'), help='要托管的目录，默认 skill 的 docs/')
    ap.add_argument('--port', type=int, default=8080)
    ap.add_argument('--host', default='0.0.0.0')
    args = ap.parse_args()

    root = os.path.abspath(args.dir)
    if not os.path.exists(os.path.join(root, 'api', 'index.json')):
        print(f'!! {root}/api/index.json 不存在，先跑: python scripts/template_import.py api')
        return 1

    socketserver.TCPServer.allow_reuse_address = True
    handler = functools.partial(Handler, directory=root)
    with socketserver.ThreadingTCPServer((args.host, args.port), handler) as httpd:
        try:
            ip = socket.gethostbyname(socket.gethostname())
        except OSError:
            ip = '127.0.0.1'
        print(f'模板接口已启动: http://{ip}:{args.port}')
        print(f'  列表  http://{ip}:{args.port}/api/index.json')
        print(f'  详情  http://{ip}:{args.port}/api/t/warm_story/index.json')
        print(f'  选型台 http://{ip}:{args.port}/template-gallery.html')
        print('  Ctrl+C 停止')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\n已停止')
    return 0


if __name__ == '__main__':
    sys.exit(main())
