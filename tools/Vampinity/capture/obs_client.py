#!/usr/bin/env python3
"""obs_client.py: a tiny stdlib-only OBS WebSocket (v5) client, just enough to grab a screenshot.

No third-party deps. Connects to OBS's WebSocket server (Tools > WebSocket Server Settings, authentication OFF),
reads the current program scene, and returns a full-size PNG of it via GetSourceScreenshot. Used by grab_stills.py.
"""
import base64
import json
import os
import socket
import struct


class ObsError(RuntimeError):
    """OBS answered a request with requestStatus.result false (the message carries its code and comment)."""


class Obs:
    def __init__(self, host, port):
        self.socket = socket.create_connection((host, port), timeout=5)
        key = base64.b64encode(os.urandom(16)).decode()
        self.socket.sendall(f"GET / HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                            f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n"
                            "Sec-WebSocket-Protocol: obswebsocket.json\r\n\r\n".encode())
        data = b""
        while b"\r\n\r\n" not in data:
            chunk = self.socket.recv(4096)
            if not chunk:
                raise EOFError("OBS closed the connection")
            data += chunk
        self.buffer = data.split(b"\r\n\r\n", 1)[1]
        if "authentication" in self.receive()["d"]:
            raise OSError("OBS asks for a password; turn it off in Tools > WebSocket Server Settings")
        self.send({"op": 1, "d": {"rpcVersion": 1}})
        self.receive()
        self.scene = self.request("GetCurrentProgramScene")["responseData"]["currentProgramSceneName"]

    def _take(self, count):
        while len(self.buffer) < count:
            chunk = self.socket.recv(1 << 20)
            if not chunk:
                raise EOFError("OBS closed the connection")
            self.buffer += chunk
        taken, self.buffer = self.buffer[:count], self.buffer[count:]
        return taken

    def receive(self):
        head = self._take(2)
        length = head[1] & 127
        if length == 126:
            length = struct.unpack(">H", self._take(2))[0]
        elif length == 127:
            length = struct.unpack(">Q", self._take(8))[0]
        return json.loads(self._take(length))

    def send(self, message):
        payload, mask = json.dumps(message).encode(), os.urandom(4)
        size = len(payload)
        head = bytes([0x81]) + (bytes([0x80 | size]) if size < 126 else bytes([0x80 | 126]) + struct.pack(">H", size))
        self.socket.sendall(head + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(payload)))

    def request(self, kind, data=None):
        self.send({"op": 6, "d": {"requestType": kind, "requestId": kind, "requestData": data or {}}})
        while True:
            answer = self.receive()
            if answer.get("op") == 7:
                return answer["d"]

    def still_png(self, scene=None):
        """Full-size PNG bytes of the scene (native canvas: no imageWidth cap)."""
        answer = self.request("GetSourceScreenshot", {"sourceName": scene or self.scene, "imageFormat": "png"})
        status = answer.get("requestStatus") or {}
        if status.get("result") is not True:
            raise ObsError(f"OBS screenshot of {scene or self.scene!r} failed: code {status.get('code')}"
                           + (f", {status['comment']}" if status.get("comment") else ""))
        return base64.b64decode(answer["responseData"]["imageData"].split(",", 1)[1])

    def close(self):
        self.socket.close()
