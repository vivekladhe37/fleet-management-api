from django.contrib import admin
from fleet.models import Robot, Mission

# Register your models here.
@admin.register(Robot)
class RobotAdmin(admin.ModelAdmin):
    list_display = ('robot_id', 'state', 'battery_level', 'current_mission')
    list_filter = ('state',)
    search_fields = ('robot_id',)
    ordering = ('robot_id',)

@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ('id', 'robot', 'command', 'destination', 'status', 'created_at')
    list_filter = ('status', 'command')
    list_select_related = ('robot',)
    ordering = ('-created_at',)


