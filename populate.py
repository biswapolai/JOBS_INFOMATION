import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sunnyjob.settings')
import django
django.setup()


from testapp.models import HydJobs,PuneJobs,BangJobs
from faker import Faker
from random import *
fake = Faker()
def phonenumbergen():
    d1 = randint(6,9)
    num = str(d1)
    for i in range(9):
        num = num + str(randint(0,9))
    return num

def populate(n):
    for i in range(n):
        fdate = fake.date()
        fcompany = fake.company()
        ftitle = fake.random_element(elements=("project Manager","Team Lead","software Engineer"))
        feligibility = fake.random_element(elements=("B-TECH","M-TECH","MCA","BCA"))
        faddress = fake.address()
        fphonenumber = phonenumbergen()
        hyd_jobs_record = HydJobs.objects.get_or_create(
            date = fdate,
            company = fcompany,
            title = ftitle,
            eligibility = feligibility,
            address = faddress,
            phonenumber = fphonenumber)
        pune_jobs_record = PuneJobs.objects.get_or_create(
            date = fdate,
            company = fcompany,
            title = ftitle,
            eligibility = feligibility,
            address = faddress,
            phonenumber = fphonenumber)
        Bng_jobs_record = BangJobs.objects.get_or_create(
            date = fdate,
            company = fcompany,
            title = ftitle,
            eligibility = feligibility,
            address = faddress,
            phonenumber = fphonenumber)
n = int(input("Enter how many Record u want gen:"))
populate(n)
print(f'{n} Record Inserted Successfullyy......')