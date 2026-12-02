# -*- coding: utf-8 -*-
"""Pure-Python gRPC service binding (grpclib) for UnityToExternal."""

import grpclib.const
import grpclib.server

from communicator_objects.unity_message_pb2 import UnityMessage


class UnityToExternalServicer(object):
    async def Exchange(self, stream: grpclib.server.Stream) -> None:
        raise NotImplementedError("Method not implemented!")

    def __mapping__(self):
        return {
            "/communicator_objects.UnityToExternal/Exchange": grpclib.const.Handler(
                self.Exchange,
                grpclib.const.Cardinality.UNARY_UNARY,
                UnityMessage,
                UnityMessage,
            )
        }


def add_UnityToExternalServicer_to_server(servicer, server):
    return servicer
