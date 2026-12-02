import asyncio
import logging
import queue
import threading

import grpclib.server

from .communicator import Communicator
from communicator_objects import UnityToExternalServicer
from communicator_objects import UnityMessage, UnityInput, UnityOutput
from .exception import UnityTimeOutException


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("unityagents")


class UnityToExternalServicerImplementation(UnityToExternalServicer):
    def __init__(self):
        self.to_main_q = queue.Queue()
        self.to_unity_q = queue.Queue()

    async def Exchange(self, stream: grpclib.server.Stream) -> None:
        request = await stream.recv_message()
        self.to_main_q.put(request)
        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(None, self.to_unity_q.get)
        if response is not None:
            await stream.send_message(response)


class RpcCommunicator(Communicator):
    def __init__(self, worker_id=0, base_port=5005):
        """
        Python side of the gRPC communication (pure-Python grpclib server).
        Python is the server and Unity the client.
        """
        self.port = base_port + worker_id
        self.worker_id = worker_id
        self.server = None
        self._loop = None
        self._thread = None
        self.unity_to_external = None
        self.is_open = False

    def _start_server_Sync(self):
        ready_event = threading.Event()
        start_error = []

        def run_loop():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            self._loop = loop
            self.server = grpclib.server.Server([self.unity_to_external])
            try:
                loop.run_until_complete(self.server.start("127.0.0.1", self.port))
            except Exception as exc:
                start_error.append(exc)
                ready_event.set()
                return
            ready_event.set()
            try:
                loop.run_until_complete(self.server.wait_closed())
            finally:
                loop.close()

        self._thread = threading.Thread(target=run_loop, daemon=True)
        self._thread.start()
        ready_event.wait(timeout=10)
        if start_error:
            raise start_error[0]

    def initialize(self, inputs: UnityInput) -> UnityOutput:
        try:
            self.unity_to_external = UnityToExternalServicerImplementation()
            self._start_server_Sync()
        except Exception:
            raise UnityTimeOutException(
                "Couldn't start socket communication because worker number {} is still in use. "
                "You may need to manually close a previously opened environment "
                "or use a different worker number.".format(str(self.worker_id))
            )
        try:
            first_msg = self.unity_to_external.to_main_q.get(timeout=30)
        except queue.Empty:
            self._stop_server()
            raise UnityTimeOutException(
                "The Unity environment took too long to respond. Make sure that :\n"
                "\t The environment does not need user interaction to launch\n"
                "\t The Academy and the External Brain(s) are attached to objects in the Scene\n"
                "\t The environment and the Python interface have compatible versions."
            )
        aca_param = first_msg.unity_output
        self.is_open = True
        message = UnityMessage()
        message.header.status = 200
        message.unity_input.CopyFrom(inputs)
        self.unity_to_external.to_unity_q.put(message)
        self.unity_to_external.to_main_q.get(timeout=30)
        return aca_param

    def exchange(self, inputs: UnityInput) -> UnityOutput:
        message = UnityMessage()
        message.header.status = 200
        message.unity_input.CopyFrom(inputs)
        self.unity_to_external.to_unity_q.put(message)
        output = self.unity_to_external.to_main_q.get(timeout=30)
        if output.header.status != 200:
            return None
        return output.unity_output

    def _stop_server(self):
        if self.server is not None and self._loop is not None and self._loop.is_running():
            self._loop.call_soon_threadsafe(self.server.close)
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=2)

    def close(self):
        """
        Sends a shutdown signal to the unity environment, and closes the gRPC connection.
        """
        if self.is_open:
            message_input = UnityMessage()
            message_input.header.status = 400
            self.unity_to_external.to_unity_q.put(message_input)
            self.is_open = False
            self._stop_server()
