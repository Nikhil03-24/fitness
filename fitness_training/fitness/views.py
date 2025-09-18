from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from .models import Trainee, Instruction

from .serializers import TraineeSerializer, InstructionSerializer

@api_view(['GET'])
def get_trainees(request):
    trainees = Trainee.objects.all()
    serializer = TraineeSerializer(trainees, many=True)
    return Response(serializer.data)
    # return JsonResponse({"message": "Trainees endpoint is working!"})


@api_view(['POST'])
def post_instruction(request):
    serializer = InstructionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Instruction saved successfully!"})
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')
    try:
        trainee = Trainee.objects.get(email=email, password=password)
        serializer = TraineeSerializer(trainee, context={"request": request})
        return Response({"role": "trainee", "user": serializer.data})
    except Trainee.DoesNotExist:
        return Response({"error": "Invalid credentials"}, status=401)

@api_view(['POST'])
def register(request):
    serializer = TraineeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully!"})
    return Response(serializer.errors, status=400)

@api_view(['GET'])
def home_view(request):
    return Response({"message": "API working."})
