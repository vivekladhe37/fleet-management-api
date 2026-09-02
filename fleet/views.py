from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from fleet.models import Robot, Mission
from fleet.serializers import RobotSerializer, CommandRequestSerializer
from fleet.permissions import IsAdminUser

class RobotViewSet(viewsets.ModelViewSet):
    queryset = Robot.objects.all()
    serializer_class = RobotSerializer

    @action(detail=True, methods=['post'])
    def send_command(self, request, pk=None):
        robot = self.get_object()
        serializer = CommandRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        mission = Mission.objects.create(
            robot=robot,
            command=serializer.validated_data['command'],
            destination=serializer.validated_data.get('destination', None)
        )
        return Response({'mission_id' : mission.id}, status=status.HTTP_202_ACCEPTED)

    @action(detail=True, methods=['post'])
    def receive_telemetry(self, request, pk=None):
        robot = self.get_object()
        robot.battery_level = request.data.get('battery_level', robot.battery_level)
        robot.state = request.data.get('state', robot.state)
        robot.save()
        return Response(RobotSerializer(robot).data)

    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def decommission(self, request, pk=None):
        robot = self.get_object()
        robot.state = Robot.OFFLINE
        robot.save()
        return Response({'status' : f'{robot.robot_id} decommissioned'})