# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_message.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import unity_output_pb2 as _unity_output_pb2
from communicator_objects import unity_input_pb2 as _unity_input_pb2
from communicator_objects import header_pb2 as _header_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n(communicator_objects/unity_message.proto\x12\x14communicator_objects\x1a\'communicator_objects/unity_output.proto\x1a&communicator_objects/unity_input.proto\x1a!communicator_objects/header.proto"\xac\x01\n\x0cUnityMessage\x12,\n\x06header\x18\x01 \x01(\x0b2\x1c.communicator_objects.Header\x127\n\x0cunity_output\x18\x02 \x01(\x0b2!.communicator_objects.UnityOutput\x125\n\x0bunity_input\x18\x03 \x01(\x0b2 .communicator_objects.UnityInputB\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_message_pb2', _globals)
