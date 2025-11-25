from django.shortcuts import render
from testapp.models import HydJobs,PuneJobs,BangJobs
from django.contrib.auth.decorators import login_required
from testapp.forms import SignpForm
# Create your views here.
def base_view(request):
    return render(request,'testapp/base.html')
def start_view(request):
    return render(request,'testapp/start.html')
def logout_view(request):
    return render(request,'testapp/logout.html')

@login_required
def hydjob_view(request):
    hyd_job = HydJobs.objects.all()
    return render(request,'testapp/hydjobs.html',{'hyd_job':hyd_job})


def punejob_view(request):
    pune_job = PuneJobs.objects.all()
    return render(request,'testapp/punejobs.html',{'pune_job':pune_job})

def bangjob_view(request):
    bng_job = BangJobs.objects.all()
    return render(request,'testapp/bangjobs.html',{'bng_job':bng_job})


from django.http import HttpResponseRedirect
def signup_form(request):
    form = SignpForm()
    if request.method == 'POST':
        form = SignpForm(request.POST)
        user = form.save()
        user.set_password(user.password)
        user.save()
        return HttpResponseRedirect('/accounts/login')
    return render(request,'testapp/signup.html',{'form':form})