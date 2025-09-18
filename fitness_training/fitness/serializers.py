from rest_framework import serializers
from .models import Trainee, Instruction

class InstructionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instruction
        fields = '__all__'

class TraineeSerializer(serializers.ModelSerializer):
    instructions = InstructionSerializer(many=True, read_only=True)
    # photo = serializers.ImageField(max_length=None, use_url=True, required=False)

    class Meta:
        model = Trainee
        fields = ['id', 'name', 'email', 'instructions']
