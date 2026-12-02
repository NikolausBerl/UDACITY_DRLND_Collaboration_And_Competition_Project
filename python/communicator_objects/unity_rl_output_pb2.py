# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_rl_output.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import agent_info_proto_pb2 as _agent_info_proto_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n*communicator_objects/unity_rl_output.proto\x12\x14communicator_objects\x1a+communicator_objects/agent_info_proto.proto"\xa3\x02\n\rUnityRLOutput\x12\x13\n\x0bglobal_done\x18\x01 \x01(\x08\x12G\n\nagentInfos\x18\x02 \x03(\x0b23.communicator_objects.UnityRLOutput.AgentInfosEntry\x1aI\n\x12ListAgentInfoProto\x123\n\x05value\x18\x01 \x03(\x0b2$.communicator_objects.AgentInfoProto\x1ai\n\x0fAgentInfosEntry\x12\x0b\n\x03key\x18\x01 \x01(\t\x12E\n\x05value\x18\x02 \x01(\x0b26.communicator_objects.UnityRLOutput.ListAgentInfoProto:\x028\x01B\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_rl_output_pb2', _globals)
