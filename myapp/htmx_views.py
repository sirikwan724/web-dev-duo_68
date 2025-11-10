from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.decorators.http import require_http_methods

ITEMS = {
        1: {"name": "Wanarase", "updated_time": 0}, 
        2: {"name": "Phaichayon", "updated_time": 2}
        }

_next_initial = 3

def next_id():
    global _next_initial;
    _next_initial += 1

def items_list(request):
    return render(request, 'myapp/htmx_learning.html', {"items": ITEMS})

def item_create(request):
    name = (request.POST.get('name') or '')
    if not name:
        return HttpResponseBadRequest('text required')
    pk = _next_initial
    next_id()
    ITEMS[pk] = {"name": name, "updated_time": 0}
    html = render_to_string('myapp/htmx_row.html', {"pk":pk, "obj": ITEMS[pk]}, request=request)
    return HttpResponse(html)

def item_update(request, pk):
    name = (request.POST.get('name') or '')
    if not name:
        return HttpResponseBadRequest('text required')
    ITEMS[pk]["name"] = name
    ITEMS[pk]["updated_time"] = ITEMS[pk].get("updated_time") + 1
    html = render_to_string('myapp/htmx_row.html', {"pk":pk, "obj": ITEMS[pk]}, request=request)
    return HttpResponse(html)

def item_detail(request, pk):
    if pk not in ITEMS:
        return HttpResponseBadRequest('bad request')
    html = "ID: "+ str(pk) + " Name: "+ ITEMS[pk]["name"] + " Update Time: "+ str(ITEMS[pk]["updated_time"])
    return HttpResponse(html)

#def item_delete
