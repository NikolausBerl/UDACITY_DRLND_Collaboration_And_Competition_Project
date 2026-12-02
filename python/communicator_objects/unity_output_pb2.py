# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_output.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import unity_rl_output_pb2 as _unity_rl_output_pb2
from communicator_objects import unity_rl_initialization_output_pb2 as _unity_rl_initialization_output_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\'communicator_objects/unity_output.proto\x12\x14communicator_objects\x1a*communicator_objects/unity_rl_output.proto\x1a9communicator_objects/unity_rl_initialization_output.proto"\xb6\x01\n\x0bUnityOutput\x126\n\trl_output\x18\x01 \x01(\x0b2#.communicator_objects.UnityRLOutput\x12S\n\x18rl_initialization_output\x18\x02 \x01(\x0b21.communicator_objects.UnityRLInitializationOutput\x12\x1a\n\x12custom_data_output\x18\x03 \x01(\tB\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_output_pb2', _globals)
