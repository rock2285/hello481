from django.views import View
from django.shortcuts import render

class Home(View):
  def get(self, request):
      return render(request, 'home.html')
  def post(self, request):
      f = int(request.POST["feet"])
      inch = 12*f
      return render(request, 'response.html',{"feet":f,"inches":inch})