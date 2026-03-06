import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.forms.models import model_to_dict
from .models import Event

@csrf_exempt
def create_event(request):
    if request.method == "POST":
        data = json.loads(request.body)

        event = Event.objects.create(
            name=data.get("name"),
            description=data.get("description"),
            location=data.get("location"),
            start_date=data.get("start_date"),
            end_date=data.get("end_date")
        )

        return JsonResponse(model_to_dict(event), status=201)

def get_all_events(request):
    if request.method == "GET":
        events = Event.objects.all()
        data = [model_to_dict(event) for event in events]

        return JsonResponse(data, safe=False)

def get_event(request, event_id):
    if request.method == "GET":
        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return JsonResponse({"error": "Event not found"}, status=404)

        return JsonResponse(model_to_dict(event))

@csrf_exempt
def update_event(request, event_id):
    if request.method == "PATCH":
        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return JsonResponse({"error": "Event not found"}, status=404)

        data = json.loads(request.body)

        event.name = data.get("name", event.name)
        event.description = data.get("description", event.description)
        event.location = data.get("location", event.location)
        event.start_date = data.get("start_date", event.start_date)
        event.end_date = data.get("end_date", event.end_date)

        event.save()

        return JsonResponse(model_to_dict(event))

@csrf_exempt
def delete_event(request, event_id):
    if request.method == "DELETE":
        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return JsonResponse({"error": "Event not found"}, status=404)

        event.delete()

        return JsonResponse({"message": "Event deleted successfully"})