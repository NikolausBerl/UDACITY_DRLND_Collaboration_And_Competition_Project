# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/environment_parameters_proto.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n7communicator_objects/environment_parameters_proto.proto\x12\x14communicator_objects"\xb5\x01\n\x1aEnvironmentParametersProto\x12_\n\x10float_parameters\x18\x01 \x03(\x0b2E.communicator_objects.EnvironmentParametersProto.FloatParametersEntry\x1a6\n\x14FloatParametersEntry\x12\x0b\n\x03key\x18\x01 \x01(\t\x12\r\n\x05value\x18\x02 \x01(\x02:\x028\x01B\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.environment_parameters_proto_pb2', _globals)
