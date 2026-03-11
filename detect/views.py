from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from django.shortcuts import redirect
from django.core.files.storage import FileSystemStorage
import subprocess
import os

def index(request):
	return render(request, 'index.html')

#Subir detectar arma de mano
def upload(request):
	if request.method == 'POST':
		uploaded_file = request.FILES['document']
		fs = FileSystemStorage()
		fs.save(uploaded_file.name, uploaded_file)
		
		#Arma de mano
		os.system('/root/Documents/proyecto/darknet/./darknet detector test /root/Documents/proyecto/darknet/cfg/openimages.data /root/Documents/proyecto/darknet/cfg/yolov3-openimages.cfg /root/Documents/proyecto/darknet/yolov3-openimages.weights /root/Documents/proyecto/darknet/'+uploaded_file.name+' -out /root/Documents/proyecto/darknet/predictions')
		#Cuchillo
		#os.system('/root/Documents/proyecto/darknet/./darknet detector test /root/Documents/proyecto/darknet/cfg/coco.data /root/Documents/proyecto/darknet/cfg/yolov3.cfg /root/Documents/proyecto/darknet/yolov3.weights /root/Documents/proyecto/darknet/'+uploaded_file.name+' -out /root/Documents/proyecto/darknet/predictions1')
		#os.system('/root/Documents/proyecto/darknet/./darknet detect /root/Documents/proyecto/darknet/cfg/yolov3.cfg /root/Documents/proyecto/darknet/yolov3.weights /root/Documents/proyecto/darknet/'+uploaded_file.name+' -out /root/Documents/proyecto/darknet/predictions')
		
		#resultado
		#return HttpResponseRedirect('/darknet/predictions.jpg')
		return render(request, 'result.html')
	#misma pagina
	return render(request, 'upload.html')

#Subir detectar cuchillo
def uploadk(request):
	if request.method == 'POST':
		uploaded_file = request.FILES['document']
		fs = FileSystemStorage()
		fs.save(uploaded_file.name, uploaded_file)
		
		#Cuchillo
		os.system('/root/Documents/proyecto/darknet/./darknet detector test /root/Documents/proyecto/darknet/cfg/coco.data /root/Documents/proyecto/darknet/cfg/yolov3.cfg /root/Documents/proyecto/darknet/yolov3.weights /root/Documents/proyecto/darknet/'+uploaded_file.name+' -out /root/Documents/proyecto/darknet/predictions1')
		
		#resultado
		return render(request, 'resultk.html')
		#return HttpResponseRedirect('/darknet/predictions1.jpg')
	#misma pagina
	return render(request, 'uploadk.html')

def result(request):
	if request.method == 'GET':
		return render(request, 'result.html')

def resultk(request):
	if request.method == 'GET':
		return render(request, 'resultk.html')		
