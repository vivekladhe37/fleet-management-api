from django.db import models

class Robot(models.Model):
    IDLE = 'IDLE'
    EXECUTING = 'EXECUTING'
    BLOCKED = 'BLOCKED'
    CHARGING = 'CHARGING'
    OFFLINE = 'OFFLINE'
    ERROR = 'ERROR'

    STATE_CHOICES = [
        (IDLE, 'Idle'),
        (EXECUTING, 'Executing'),
        (BLOCKED, 'Blocked'),
        (CHARGING, 'Charging'),
        (OFFLINE, 'Offline'),
        (ERROR, 'Error'),
    ]

    robot_id = models.CharField(max_length=100, unique=True)
    state = models.CharField(max_length=20, choices=STATE_CHOICES, default=IDLE)
    battery_level = models.FloatField(default=100.0)
    current_mission = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.robot_id

class Mission(models.Model):
    MOVE = 'MOVE'
    PICK = 'PICK'
    CHARGE = 'CHARGE'

    COMMAND_CHOICES = [
        (MOVE, 'Move'),
        (PICK, 'Pick'),
        (CHARGE, 'Charge'),
    ]

    PENDING = 'PENDING'
    IN_PROGRESS = 'IN_PROGRESS'
    COMPLETED = 'COMPLETED'
    FAILED = 'FAILED'

    STATUS_CHOICES = [
        (PENDING, 'Pending'),
        (IN_PROGRESS, 'In Progress'),
        (COMPLETED, 'Completed'),
        (FAILED, 'Failed'),
    ]

    robot = models.ForeignKey(Robot, on_delete=models.CASCADE, related_name='missions')
    command = models.CharField(max_length=20, choices=COMMAND_CHOICES)
    destination = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.command} -> {self.robot.robot_id}"