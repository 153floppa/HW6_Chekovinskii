import os
import socket
import time
from pathlib import Path
from shutil import copy2
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from tempfile import TemporaryDirectory
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server(process: Popen, log_path: Path, port: int) -> None:
    deadline = time.monotonic() + 15
    marker = f"Server is running on http://localhost:{port}"
    while process.poll() is None and time.monotonic() < deadline:
        if marker in log_path.read_text(encoding="utf-8", errors="replace"):
            return
        time.sleep(0.1)
    log = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Server did not start on port {port}\n{log}")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield server_url
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"

        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            port = listener.getsockname()[1]

        with TemporaryDirectory() as work_dir:
            for jar_path in server_dir.glob("*.jar"):
                copy2(jar_path, work_dir)
            yield from self._start_server(work_dir, port)

    @staticmethod
    def _start_server(work_dir: str, port: int):
        log_path = Path(work_dir) / "server.log"
        with log_path.open("w") as log, Popen(
            ["java", "-jar", "HomeTask04Java.jar", str(port)],
            cwd=work_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        ) as process:
            try:
                _wait_server(process, log_path, port)
                yield f"http://127.0.0.1:{port}"
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.communicate()

    @pytest.fixture(autouse=True)
    def setup_client(self, server_for_tests):
        self.client = Client(server_for_tests, None)

    def test_client_register_success(self):
        login = f"register_{uuid4().hex}"

        account = self.client.register(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)

    def test_client_login_success(self):
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        account = self.client.login(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)
