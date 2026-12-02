# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/unity_rl_input.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import agent_action_proto_pb2 as _agent_action_proto_pb2
from communicator_objects import environment_parameters_proto_pb2 as _environment_parameters_proto_pb2
from communicator_objects import command_proto_pb2 as _command_proto_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n)communicator_objects/unity_rl_input.proto\x12\x14communicator_objects\x1a-communicator_objects/agent_action_proto.proto\x1a7communicator_objects/environment_parameters_proto.proto\x1a(communicator_objects/command_proto.proto"\xb4\x03\n\x0cUnityRLInput\x12K\n\ragent_actions\x18\x01 \x03(\x0b24.communicator_objects.UnityRLInput.AgentActionsEntry\x12P\n\x16environment_parameters\x18\x02 \x01(\x0b20.communicator_objects.EnvironmentParametersProto\x12\x13\n\x0bis_training\x18\x03 \x01(\x08\x123\n\x07command\x18\x04 \x01(\x0e2".communicator_objects.CommandProto\x1aM\n\x14ListAgentActionProto\x125\n\x05value\x18\x01 \x03(\x0b2&.communicator_objects.AgentActionProto\x1al\n\x11AgentActionsEntry\x12\x0b\n\x03key\x18\x01 \x01(\t\x12F\n\x05value\x18\x02 \x01(\x0b27.communicator_objects.UnityRLInput.ListAgentActionProto:\x028\x01B\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.unity_rl_input_pb2', _globals)
