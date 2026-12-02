# -*- coding: utf-8 -*-
# Modernized for Protobuf 4+/5+/6+/7+ from communicator_objects/brain_parameters_proto.proto
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from communicator_objects import resolution_proto_pb2 as _resolution_proto_pb2
from communicator_objects import brain_type_proto_pb2 as _brain_type_proto_pb2
from communicator_objects import space_type_proto_pb2 as _space_type_proto_pb2

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n1communicator_objects/brain_parameters_proto.proto\x12\x14communicator_objects\x1a+communicator_objects/resolution_proto.proto\x1a+communicator_objects/brain_type_proto.proto\x1a+communicator_objects/space_type_proto.proto"\xc6\x03\n\x14BrainParametersProto\x12\x1f\n\x17vector_observation_size\x18\x01 \x01(\x05\x12\'\n\x1fnum_stacked_vector_observations\x18\x02 \x01(\x05\x12\x1a\n\x12vector_action_size\x18\x03 \x01(\x05\x12A\n\x12camera_resolutions\x18\x04 \x03(\x0b2%.communicator_objects.ResolutionProto\x12"\n\x1avector_action_descriptions\x18\x05 \x03(\t\x12F\n\x18vector_action_space_type\x18\x06 \x01(\x0e2$.communicator_objects.SpaceTypeProto\x12K\n\x1dvector_observation_space_type\x18\x07 \x01(\x0e2$.communicator_objects.SpaceTypeProto\x12\x12\n\nbrain_name\x18\x08 \x01(\t\x128\n\nbrain_type\x18\t \x01(\x0e2$.communicator_objects.BrainTypeProtoB\x1f\xaa\x02\x1cMLAgents.CommunicatorObjectsb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'communicator_objects.brain_parameters_proto_pb2', _globals)
