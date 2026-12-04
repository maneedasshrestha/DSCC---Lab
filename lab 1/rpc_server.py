from concurrent import futures

import grpc

import exam_pb2
import exam_pb2_grpc
from exam_data import RESULTS


class ResultService(exam_pb2_grpc.ResultServiceServicer):
    def GetResult(self, request, context):
        print(f"GetResult called for {request.student_id}")
        if request.student_id not in RESULTS:
            return exam_pb2.ResultReply(student_id=request.student_id, status="NOT FOUND")
        marks = RESULTS[request.student_id]
        status = "PASS" if marks >= 40 else "FAIL"
        return exam_pb2.ResultReply(student_id=request.student_id, marks=marks, status=status)


server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
exam_pb2_grpc.add_ResultServiceServicer_to_server(ResultService(), server)
server.add_insecure_port("0.0.0.0:50051")
server.start()
print("gRPC result server listening on port 50051")
server.wait_for_termination()
