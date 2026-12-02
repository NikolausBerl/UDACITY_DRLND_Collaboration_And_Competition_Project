# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_input.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import unity_rl_input_pb2 as _unity_rl_input_pb2
from communicator_objects import unity_rl_initialization_input_pb2 as _unity_rl_initialization_input_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n&communicator_objects/unity_input.proto\x12\x14communicator_objects\x1a)communicator_objects/unity_rl_input.proto\x1a8communicator_objects/unity_rl_initialization_input.proto"\xb0\x01\n\nUnityInput\x124\n\x08rl_input\x18\x01 \x01(\x0b2".communicator_objects.UnityRLInput\x12Q\n\x17rl_initialization_input\x18\x02 \x01(\x0b20.communicator_objects.UnityRLInitializationInput\x12\x19\n\x11custom_data_input\x18\x03 \x01(\x05B\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_input_pb2', _globals)
