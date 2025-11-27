from django.shortcuts import render
from app.models import Resume1
from app.models import Resume2
from app.models import Resume3, Resume4, Resume5
from app.models import Visit1
from app.models import Payment
from app.models import Invitation1
from app.models import AdminMaster
from django.http import HttpResponse
from django.http import JsonResponse
from app.models import Registration
from app.models import Job
from app.models import AppliedJob

# from mailjet_rest import Client

# Create your views here.

def openHome(request):
    return render(request, 'web/index.html');

def recommendations(request):
    skills = request.session.get('web_skills', [])
    return render(request, 'web/recommendations.html', {'skills': skills})

def viewTemplates(request):
    return render(request, 'web/Template.html');

def viewWebsites(request):
    return render(request, 'web/websites.html');


def viewGpdemo(request):
    return render(request, 'web/websites/gp_business/index.html');

def viewVisiting(request):
    return render(request, 'web/Visit-cards.html');


def sales(request):
    return render(request, 'admin/sales.html');

def viewFirstVisitingForm(request):
    if 'web_email' in request.session:
        return render(request, 'web/visitform1.html');
    else:
        return render(request, 'web/login.html');

def viewSecondVisitingForm(request):
    if 'web_email' in request.session:
        return render(request, 'web/visitform2.html');
    else:
        return render(request, 'web/login.html');

def viewThirdVisitingForm(request):
    if 'web_email' in request.session:
        return render(request, 'web/visitform3.html');
    else:
        return render(request, 'web/login.html');

def viewFourthVisitingForm(request):
    if 'web_email' in request.session:
        return render(request, 'web/visitform4.html');
    else:
        return render(request, 'web/login.html');

def viewInvitation(request):
    return render(request, 'web/invitation.html');


def viewAbout(request):
    return render(request, 'web/about.html');

def viewLogin(request):
    return render(request, 'web/login.html');

def viewRegister(request):
    return render(request, 'web/register.html');


def viewResumepage(request):
    return render(request, 'web/resume-page1.html');

def viewResume(request):
    return render(request, 'web/resume.html');

def viewResume1(request):
    return render(request, 'web/resume1.html');

def viewResume2(request):
    return render(request, 'web/resume2.html');

def viewResume3(request):
    return render(request, 'web/resume3.html');

def viewResume4(request):
    return render(request, 'web/resume4.html');

def viewResume5(request):
    return render(request, 'web/resume5.html');

def viewRindex1(request):
    return render(request, 'web/resumeindex1.html');

def viewRindex2(request):
    return render(request, 'web/resumeindex2.html');

def viewRindex3(request):
    return render(request, 'web/resumeindex3.html');

def viewRindex4(request):
    return render(request, 'web/resumeindex4.html');

def viewRindex5(request):
    return render(request, 'web/resumeindex5.html');

def adminLogin(request):
    return render(request, 'admin/signin.html');


#WebResume===================================================
def viewsWebResume1(request):
    if request.POST['action'] == "add":
        Resume1.objects.create(
            re_about = request.POST['InputAboutMe'],
            re_name = request.POST['InputName'],
            re_skill1 = request.POST['InputSkill1'],
            re_skill2 = request.POST['InputSkill2'],
            re_skill3 = request.POST['InputSkill3'],
            re_skill4 = request.POST['InputSkill4'],
            re_education1 = request.POST['InputEduction1'],
            re_education2 = request.POST['InputEduction2'],
            re_education3 = request.POST['InputEduction3'],
            re_education4 = request.POST['InputEduction4'],
            re_experience1 = request.POST['InputExperience1'],
            re_experience2 = request.POST['InputExperience2'],
            re_experience3 = request.POST['InputExperience3'],
            re_experience4 = request.POST['InputExperience4'],
            re_address = request.POST['InputAddress'],
            re_phone = request.POST['InputAlterNumber'],
            re_email = request.POST['InputEmail'],
            re_image = request.FILES['InputUploadFile'],
            re_created_by = request.session['web_email']
        )
        # data = Visit1.objects.last();
        data = Resume1.objects.filter(re_created_by=request.session['web_email']).values();
        data = list(data)
        dictValue = data[-1]
        # print(dictValue);
        return HttpResponse(dictValue['re_id']); 

        return HttpResponse();  

def viewsWebResume2(request):
    if request.POST['action'] == "add":
        Resume2.objects.create(
            re_about = request.POST['InputAboutMe'],
            re_name = request.POST['InputName'],
            # re_skill1 = request.POST['InputSkill1'],
            # re_skill2 = request.POST['InputSkill2'],
            # re_skill3 = request.POST['InputSkill3'],
            # re_skill4 = request.POST['InputSkill4'],
            re_education1 = request.POST['InputEduction1'],
            re_education2 = request.POST['InputEduction2'],
            re_education3 = request.POST['InputEduction3'],
            re_education4 = request.POST['InputEduction4'],
            re_experience1 = request.POST['InputExperience1'],
            re_experience2 = request.POST['InputExperience2'],
            re_experience3 = request.POST['InputExperience3'],
            re_experience4 = request.POST['InputExperience4'],
            re_address = request.POST['InputAddress'],
            re_phone = request.POST['InputAlterNumber'],
            re_email = request.POST['InputEmail'],
            re_image = request.FILES['InputUploadFile'],
            re_created_by = request.session['web_email']
        )
        data = Resume2.objects.filter(re_created_by=request.session['web_email']).values();
        data = list(data)
        dictValue = data[-1]
        # print(dictValue);
        return HttpResponse(dictValue['re_id']); 

def viewsWebResume3(request):
    if request.POST['action'] == "add":
        Resume3.objects.create(
            re_about = request.POST['InputAboutMe'],
            re_name = request.POST['InputName'],
            re_skill1 = request.POST['InputSkill1'],
            re_skill2 = request.POST['InputSkill2'],
            re_skill3 = request.POST['InputSkill3'],
            re_skill4 = request.POST['InputSkill4'],
            re_education1 = request.POST['InputEduction1'],
            re_education2 = request.POST['InputEduction2'],
            re_education3 = request.POST['InputEduction3'],
            re_education4 = request.POST['InputEduction4'],
            re_address = request.POST['InputAddress'],
            re_phone = request.POST['InputAlterNumber'],
            re_email = request.POST['InputEmail'],
            re_image = request.FILES['InputUploadFile'],
            re_created_by = request.session['web_email']
        )
        data = Resume2.objects.filter(re_created_by=request.session['web_email']).values();
        data = list(data)
        dictValue = data[-1]
        # print(dictValue);
        return HttpResponse(dictValue['re_id']);

def viewsWebResume4(request):
    if request.POST['action'] == "add":
        Resume4.objects.create(
            re_about = request.POST['InputAboutMe'],
            re_name = request.POST['InputName'],
            re_job_title = request.POST['InputJobTitle'],
            re_skill1 = request.POST['InputSkill1'],
            re_skill2 = request.POST['InputSkill2'],
            re_skill3 = request.POST['InputSkill3'],
            re_skill4 = request.POST['InputSkill4'],
            re_education1 = request.POST['InputEduction1'],
            re_education2 = request.POST['InputEduction2'],
            re_education3 = request.POST['InputEduction3'],
            re_education4 = request.POST['InputEduction4'],
            re_experience1 = request.POST['InputExperience1'],
            re_experience2 = request.POST['InputExperience2'],
            re_experience3 = request.POST['InputExperience3'],
            re_experience4 = request.POST['InputExperience4'],
            re_address = request.POST['InputAddress'],
            re_phone = request.POST['InputAlterNumber'],
            re_email = request.POST['InputEmail'],
            # re_image = request.FILES['InputUploadFile'],
            re_created_by = request.session['web_email']
        )
        data = Resume4.objects.filter(re_created_by=request.session['web_email']).values();
        data = list(data)
        dictValue = data[-1]
        # print(dictValue);
        return HttpResponse(dictValue['re_id']);

def viewsWebResume5(request):
    if request.POST['action'] == "add":
        Resume5.objects.create(
            re_about = request.POST['InputAboutMe'],
            re_name = request.POST['InputName'],
            re_job_title = request.POST['InputJobTitle'],
            re_skill1 = request.POST['InputSkill1'],
            re_skill2 = request.POST['InputSkill2'],
            re_skill3 = request.POST['InputSkill3'],
            re_skill4 = request.POST['InputSkill4'],
            re_education1 = request.POST['InputEduction1'],
            re_education2 = request.POST['InputEduction2'],
            re_education3 = request.POST['InputEduction3'],
            re_education4 = request.POST['InputEduction4'],
            re_experience1 = request.POST['InputExperience1'],
            re_experience2 = request.POST['InputExperience2'],
            re_experience3 = request.POST['InputExperience3'],
            re_experience4 = request.POST['InputExperience4'],
            re_language1 = request.POST['InputLanguage1'],
            re_language2 = request.POST['InputLanguage2'],
            re_language3 = request.POST['InputLanguage3'],
            re_language4 = request.POST['InputLanguage4'],
            re_address = request.POST['InputAddress'],
            re_phone = request.POST['InputAlterNumber'],
            re_email = request.POST['InputEmail'],
            re_image = request.FILES['InputUploadFile'],
            re_created_by = request.session['web_email']
        )
        data = Resume5.objects.filter(re_created_by=request.session['web_email']).values();
        data = list(data)
        dictValue = data[-1]
        # print(dictValue);
        return HttpResponse(dictValue['re_id']);
# =========================================================================  Visit  ====================

def registerDetails(request):
    if Registration.objects.filter(us_email=request.POST['txtEmail'], us_status='0').exists():
        return HttpResponse("1")
    else:
        lclID = Registration.objects.count()
        status = "0"
    

        lclNewID = lclID + 1

        Registration.objects.create (
            us_id = lclNewID,
            us_name = request.POST['txtName'],
            us_email = request.POST['txtEmail'],
            us_password = request.POST['txtPassword'],
            us_mobile = request.POST['txtMobileNo'],
            us_secret_code = request.POST['txtSecretCode'],   
            us_skills = request.POST['txtSkills'],
            us_status = status,

        )

        return HttpResponse(request.POST['txtEmail'])

def userLoginValidate(request):
    if Registration.objects.filter(us_email=request.POST['txtEmail'], us_password=request.POST['txtPassword'], us_status='0').count() > 0:
        products_json = Registration.objects.filter(us_email=request.POST['txtEmail']).values()
        data = list(products_json)
        dictValue = data[0]
        request.session['web_email'] = dictValue['us_email']
        request.session['web_name'] = dictValue['us_name']
        request.session['web_phone'] = dictValue['us_mobile']
        request.session['web_skills'] = dictValue['us_skills']
        return HttpResponse("1")
    else:
        return HttpResponse("0")

def check_recommendations(request):
    skills = request.session.get('web_skills', [])
    return render(request, 'web/recommendations.html', {'skills': skills})



def visitPayment(request):
     Payment.objects.create (
        py_card_id = request.POST['visit1'],
        py_user_name = request.session['web_name'],
        py_user_email = request.session['web_email'],
        py_amount = request.POST['amount'],

    )
     api_key = 'aac6730a0dc8a5b7c81cf4c35f650567'
     api_secret = '5f1c7d8729dd7e93b78796ad6ba7697f'
     mailjet = Client(auth=(api_key, api_secret), version='v3.1')
     data = {
     'Messages': [
     {
     "From": {
     "Email": "shaheennkadakol@gmail.com",
     "Name": "Digital Card Generator"
     },
     "To": [
     {
     "Email": request.session['web_email'],
     "Name": request.session['web_name']
     }
     ],
     "Subject": "Greetings from Digital Card Generator.",
     "TextPart": "FoodDonation",
     "HTMLPart": "<h3> Payment of ₹" +  request.POST['amount'] + "successful. Thank you",
     "CustomID": "AppGettingStartedTest"
     }
     ]
     }
     result = mailjet.send.create(data=data)
     print(result.status_code)
     print(result.json())
     return HttpResponse("0")

def resumeDetails1(request):

    

    return render(request, 'web/resume_details1.html');

def resumeDetailsAjax1(request):
    data = Resume1.objects.filter(re_id=request.POST['id']).values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def resumeDetails2(request):
    return render(request, 'web/resume_details2.html');

def resumeDetailsAjax2(request):
    data = Resume2.objects.filter(re_id=request.POST['id']).values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def resumeDetails3(request):
    return render(request, 'web/resume_details3.html');

def resumeDetailsAjax3(request):
    data = Resume3.objects.filter(re_id=request.POST['id']).values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def resumeDetails4(request):
    return render(request, 'web/resume_details4.html');

def resumeDetailsAjax4(request):
    data = Resume4.objects.filter(re_id=request.POST['id']).values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def resumeDetails5(request):
    return render(request, 'web/resume_details5.html');

def resumeDetailsAjax5(request):
    data = Resume5.objects.filter(re_id=request.POST['id']).values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def adminMasterDetails(request):
    if request.POST['action'] == "add":
        AdminMaster.objects.create(ad_name = request.POST['txtName'],ad_mobile = request.POST['txtNumber'],ad_email = request.POST['txtEmail'],ad_password = request.POST['txtPassword']) 

    elif request.POST['action'] == "getData":
        data = AdminMaster.objects.filter(ad_status='0').values()
        data = list(data)
        values = JsonResponse(data, safe=False)
        return values
        
    elif request.POST['action'] == "update":
        data = AdminMaster.objects.filter(ad_id=request.POST['id']).update(ad_name = request.POST['txtName1'],ad_mobile = request.POST['txtContact1'],ad_email = request.POST['txtEmail1']);
        
    elif request.POST['action'] == "delete":
        data = AdminMaster.objects.filter(ad_id=request.POST['id']).update(ad_status='1')
    
    return HttpResponse()

def jobDetails(request):
    if request.POST['action'] == "add":
        Job.objects.create(jb_name = request.POST['txtJobName'],jb_mobile = request.POST['txtNumber'],jb_email = request.POST['txtEmail'],jb_company_name = request.POST['txtCompanyName'],jb_location = request.POST['txtLocation'],jb_salary = request.POST['txtSalary'],jb_description = request.POST['txtDescription']) 

    elif request.POST['action'] == "getData":
        data = Job.objects.filter(jb_status='0').values()
        data = list(data)
        values = JsonResponse(data, safe=False)
        return values
        
    elif request.POST['action'] == "update":
        data = Job.objects.filter(jb_id=request.POST['id']).update(jb_name = request.POST['txtJobName1'],jb_mobile = request.POST['txtNumber1'],jb_email = request.POST['txtEmail1'],jb_company_name = request.POST['txtCompanyName1'],jb_location = request.POST['txtLocation1'],jb_salary = request.POST['txtSalary1'],jb_description = request.POST['txtDescription1']);
        
    elif request.POST['action'] == "delete":
        data = Job.objects.filter(jb_id=request.POST['id']).update(jb_status='1')
    
    return HttpResponse()

def viewAdminIndex(request):
    data = Payment.objects.filter(py_status = 0).count()
    context = {};
    context['Payment'] = data;
    return render(request, 'admin/adminindex.html',context);

def adminlog(request):
    return render(request, 'admin/adminlogin.html');

def viewManageUser(request):
    return render(request, 'admin/manageuser.html');

def viewPayment(request):
    return render(request, 'admin/payment.html');

def viewAdmin_Master(request):
    return render(request, 'admin/admin_master.html');

def viewPost_Jobs(request):
    return render(request, 'admin/Post_Jobs.html');

def getPayment(request):
    data = Payment.objects.filter().values();
    data = list(data)
    value = JsonResponse(data, safe=False)
    return value

def loginValidate(request):
    if AdminMaster.objects.filter(ad_email=request.POST['txtEmail'], ad_password=request.POST['txtPassword'], ad_status='0').exists():
        products_json = AdminMaster.objects.filter(ad_email=request.POST['txtEmail']).values()
        data = list(products_json)
        dictValue = data[0]
        request.session['web_email'] = dictValue['ad_email']
        request.session['web_name'] = dictValue['ad_name']
        request.session['web_phone'] = dictValue['ad_mobile']
        return HttpResponse("1")
    else:
        return HttpResponse("0")

def profitDetails(request):
    cart_json = Payment.objects.filter(py_created_date__gte = request.POST['selFromDate'],py_created_date__lte = request.POST['selToDate']).values()
    data = list(cart_json)
    value = JsonResponse(data, safe=False)
    return value


def Logout(request):
    request.session.delete()
    return render(request, 'web/login.html');

def checkUserSession(request):
    if "web_email" in request.session:
        return HttpResponse(1)
    else:
        return HttpResponse(0)

def forgotPassword(request):
    return render(request, 'web/forgot_password.html');

def checkWebEmail(request):
    if Registration.objects.filter(us_email=request.POST['txtEmail'], us_secret_code=request.POST['txtSecretKey']).exists():
        request.session['forgot_email'] = request.POST['txtEmail'];
        return HttpResponse(1);
    else:
        return HttpResponse(10);

def updatePassword(request):
    return render(request, 'web/update_password.html');

def webUpdateForgotPassword(request):
    Registration.objects.filter(us_email = request.session['forgot_email']).update(
        us_password = request.POST['txtPassword']
    )
    return HttpResponse()

def resumePayment(request):
     Payment.objects.create (
        py_card_id = request.POST['resume1'],
        py_user_name = request.session['web_name'],
        py_user_email = request.session['web_email'],
        py_amount = request.POST['amount'],

    )
     return HttpResponse("0")


def getWebJobs(request):
    data = Job.objects.filter(jb_status="0").values()
    data = list(data)
    values = JsonResponse(data, safe=False)
    return values

def webApplyJob(request):
    if "web_email" in request.session:
        if AppliedJob.objects.filter(aj_jb_id=request.POST['id'], aj_us_email=request.session['web_email']).exists():
            return HttpResponse("2")
        else:
            AppliedJob.objects.create (
                aj_jb_id = request.POST['id'],
                aj_us_email = request.session['web_email'],
                aj_us_name = request.session['web_name'],
                aj_company_name = request.POST['companyName'],
                aj_job_name = request.POST['jbName']
            )
            return HttpResponse("0")
    else:
        return HttpResponse("1")
    

def viewApplied(request):
    return render(request, 'admin/applied.html');

def getApplied(request):
    data = AppliedJob.objects.filter().values()
    data = list(data)
    values = JsonResponse(data, safe=False)
    return values