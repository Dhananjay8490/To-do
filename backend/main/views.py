from rest_framework.decorators import api_view
from rest_framework.response import Response
from main.models import Todo
from main.serializers import TodoSerializer
# Create your views here.

todos=[]

@api_view(['POST'])
def createTodo(request):
    # id = random.randint(1000, 99999)
    # title = request.data.get('title')
    # todos.append({"id": id ,"title": title})

    Todo.objects.create(
        title = request.data.get('title')
    ).save()
    return Response({"message":"create todo successfully"})

@api_view(['GET'])
def retriveTodo(request):
    data = Todo.objects.all()
    serializer = TodoSerializer(data, many= True)
    return Response({"todos": serializer.data})

@api_view(['DELETE'])
def deleteTodo(request):
    # global todos
    # todoId = request.data.get('todoId')
    # result = list(filter(lambda todo : todo['id'] != todoId, todos))
    # todos = result
    Todo.objects.get(id = request.data.get('todoId')).delete()
    return Response({"message":" todo deleted successfully"})

@api_view(['PUT'])
def updateTodo(request):
    todoId = request.data.get('todoId')
    title = request.data.get('title')
    # for todo in todos:
    #     if todo['id'] == todoId:
    #         todo['title'] = title
    #         break
    todo = Todo.objects.get(id=todoId)
    todo.title = title
    todo.save()
    return Response({"message":" todo updated successfully"})
    
