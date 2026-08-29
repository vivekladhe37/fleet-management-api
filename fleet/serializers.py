from rest_framework import serializers
from fleet.models import Robot, Mission

class RobotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Robot
        fields = ['id', 'robot_id', 'state', 'battery_level', 'current_mission']

class MissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mission
        fields = ['id', 'robot', 'command', 'destination', 'status', 'created_at']

class CommandRequestSerializer(serializers.Serializer):
    command = serializers.ChoiceField(choices=Mission.COMMAND_CHOICES)
    destination = serializers.CharField(required=False, allow_blank=True)

    def validate(self, data):
        if data['command'] == Mission.MOVE and not data.get('destination'):
            raise serializers.ValidationError(
                "destination is required when command is MOVE"
            )

        return data