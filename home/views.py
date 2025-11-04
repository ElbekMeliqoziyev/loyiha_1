from django.shortcuts import render

from django.http import HttpResponse, HttpRequest

def home(request):
    return HttpResponse("Salom bu meni yangi loyiham")


def rasm(request):
    return HttpResponse("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bike</title>
</head>
<body>
    <h1>Naked bike</h1>
   <img src="naked_bike.webp" alt="bu yerda rasm mavjud">
   
</body>
</html>""")