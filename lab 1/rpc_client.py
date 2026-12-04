import sys

import grpc

import exam_pb2
import exam_pb2_grpc


def get_result(student_id):
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = exam_pb2_grpc.ResultServiceStub(channel)
        return stub.GetResult(exam_pb2.ResultRequest(student_id=student_id))


for student_id in sys.argv[1:]:
    result = get_result(student_id)
    print(f"{result.student_id}: {result.marks} marks - {result.status}")
