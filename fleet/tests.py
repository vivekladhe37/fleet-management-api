from rest_framework.test import APIClient
from rest_framework import status
from django.test import TestCase
from fleet.models import Robot, Mission
from django.contrib.auth.models import User

class RobotAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')

    def _get_token(self):
        response = self.client.post('/api/token/' ,{
            'username': 'testuser',
            'password': 'testpass123'
        }, format='json')
        return response.data['access']

    def _auth_client(self):
        token = self._get_token()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_create_robot(self):
        self._auth_client()
        response = self.client.post('/api/robots/', {
            'robot_id' : 'robot_1',
            'battery_level' : 100.0
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Robot.objects.count(), 1)

    def test_create_robot_without_auth(self):
        response = self.client.post('/api/robots/', {
            'robot_id' : 'robot_1'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_robots(self):
        Robot.objects.create(robot_id = 'robot_1')
        response = self.client.get('/api/robots/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_single_robot(self):
        robot = Robot.objects.create(robot_id='robot_1')
        response = self.client.get(f'/api/robots/{robot.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['robot_id'], 'robot_1')

    def test_send_command_valid(self):
        self._auth_client()
        robot = Robot.objects.create(robot_id = 'robot_1')
        response = self.client.post(f'/api/robots/{robot.id}/send_command/', {
            'command' : 'MOVE',
            'destination' : 'Zone_A'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_202_ACCEPTED)
        self.assertEqual(Mission.objects.count(), 1)

    def test_send_command_invalid(self):
        self._auth_client()
        robot = Robot.objects.create(robot_id='robot_1')
        response = self.client.post(f'/api/robots/{robot.id}/send_command/', {
            'command' : 'FLY'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_send_command_nonexistent_robot(self):
        self._auth_client()
        response = self.client.post(f'/api/robots/999/send_command/', {
            'command' : 'MOVE'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_send_command_without_auth(self):
        robot = Robot.objects.create(robot_id='robot_1')
        response = self.client.post(f'/api/robots/{robot.id}/send_command/', {
            'command' : 'MOVE'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_receive_telemetry(self):
        self._auth_client()
        robot = Robot.objects.create(robot_id='robot_1')
        response = self.client.post(f'/api/robots/{robot.id}/receive_telemetry/', {
            'battery_level' : 45.0,
            'state' : 'EXECUTING'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['battery_level'], 45.0)

    def test_decommission_as_admin(self):
        self._auth_client()
        self.user.is_staff = True
        self.user.save()
        robot = Robot.objects.create(robot_id='robot_1')
        response = self.client.post(f'/api/robots/{robot.id}/decommission/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        robot.refresh_from_db()
        self.assertEqual(robot.state, Robot.OFFLINE)

    def test_decommission_as_regular_user(self):
        self._auth_client()
        robot = Robot.objects.create(robot_id="robot_1")
        response = self.client.post(f'/api/robots/{robot.id}/decommission/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)