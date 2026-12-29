from rest_framework import viewsets

from .models import ToDo
from .serializers import ToDoSerializer


class ToDoViewSet(viewsets.ModelViewSet):
    queryset = ToDo.objects.order_by('id')
    serializer_class = ToDoSerializer
