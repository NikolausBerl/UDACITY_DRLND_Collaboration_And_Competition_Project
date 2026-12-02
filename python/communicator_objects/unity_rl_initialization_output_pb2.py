# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_rl_initialization_output.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import brain_parameters_proto_pb2 as _brain_parameters_proto_pb2
from communicator_objects import environment_parameters_proto_pb2 as _environment_parameters_proto_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n9communicator_objects/unity_rl_initialization_output.proto\x12\x14communicator_objects\x1a1communicator_objects/brain_parameters_proto.proto\x1a7communicator_objects/environment_parameters_proto.proto"\xe6\x01\n\x1bUnityRLInitializationOutput\x12\x0c\n\x04name\x18\x01 \x01(\t\x12\x0f\n\x07version\x18\x02 \x01(\t\x12\x10\n\x08log_path\x18\x03 \x01(\t\x12D\n\x10brain_parameters\x18\x05 \x03(\x0b2*.communicator_objects.BrainParametersProto\x12P\n\x16environment_parameters\x18\x06 \x01(\x0b20.communicator_objects.EnvironmentParametersProtoB\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_rl_initialization_output_pb2', _globals)
