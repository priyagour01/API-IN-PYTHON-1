from django.shortcuts import render
from django.http import JsonResponse , HttpResponse
from.models import Car
from.serializers import CarSerializer
import json
from django.views.decorators.csrf import csrf_exempt


# Create your views here.
@csrf_exempt
def car_list(req):
    if req.method== 'POST':
        print("Post comes from ve-code")
        print(req.body)
        data = json.loads(req.body)
        print(data)
        print(type(data))
        Car.objects.create(name=data['name'],brand=data['brand'],price_per_day=data['price_per_day'])
        print('data save')
        d = {'msg':"data saved"}
        return JsonResponse(d)
    else:
        all_car = Car.objects.all()
        serializer = CarSerializer(all_car , many= True)
        # return JsonResponse(serializer.data , safe=False)
        J_data = json.dumps(serializer.data)
        # print(J_data)
        return HttpResponse(J_data , content_type='application/json')


    # all_car = Car.objects.all()
    # serializer = CarSerializer(all_car , many= True)
    # # return JsonResponse(serializer.data , safe=False)
    # J_data = json.dumps(serializer.data)
    # # print(J_data)
    # return HttpResponse(J_data , content_type='application/json')

    # print(serializer)
    # print(serializer.data)
    # print(type(serializer.data))
   
@csrf_exempt
def car_detail(req,pk):
    if req.method== 'DELETE':
        # id = pk
        # data = Car.objects.get(id=id)
        # data.delete()
        # return JsonResponse({'msg':'object delete'})
        json_data = req.body
        py_data = json.loads(json_data)
        id = py_data['id']
        print(id)
        data = Car.objects.get(id=id)
        data.delete()
        return JsonResponse({'msg':'object delete'})
    
    elif req.method== 'PATCH':
        id = pk 
        data = Car.objects.get(id=6)
        p_data = json.loads(req.body)
        data.name =p_data['name']
        data.save()
        return JsonResponse({'msg':'data update'})
    






    Car_data =Car.objects.get(id=pk)
    serializer = CarSerializer(Car_data)
    # return JsonResponse(serializer.data , safe=False)
    J_data = json.dumps(serializer.data)
    # print(J_data)
    return HttpResponse(J_data , content_type='application/json')
    
