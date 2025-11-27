"""project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path("", views.openHome),
    path("index/", views.openHome),
    path("recommendations/", views.recommendations),
    path("Template/", views.viewTemplates),
    path("websites/", views.viewWebsites),
    # path("first_personal_website/", views.viewFirstPersonal),
    # path("second_personal_website/", views.viewSecondPersonal),
    # path("first_business_website/", views.viewFirstBusiness),
    # path("second_business_website/", views.viewSecondBusiness),
    path("index.html/", views.viewGpdemo),
    path("Visit-cards/", views.viewVisiting),
    path("visitform1/", views.viewFirstVisitingForm),
    path("visitform2/", views.viewSecondVisitingForm),
    path("visitform3/", views.viewThirdVisitingForm),
    path("visitform4/", views.viewFourthVisitingForm),
    path("invitation/", views.viewInvitation),
    # path("first_invitation_form/", views.viewFirstInvitation),
    # path("second_invitation_form/", views.viewSecondInvitation),
    # path("third_invitation_form/", views.viewThirdInvitation),
    path("about/", views.viewAbout),
    path("login/", views.viewLogin),
    path("register/", views.viewRegister),
    # path("personal_website1/", views.openPersonalWebsite1),
    path("resume/", views.viewResume),
    path("resumepage/", views.viewResumepage),
    path("resume1/", views.viewResume1),
    path("resume2/", views.viewResume2),
    path("resume3/", views.viewResume3),
    path("resume4/", views.viewResume4),
    path("resume5/", views.viewResume5),
    path("rindex1/", views.viewRindex1),
    path("rindex2/", views.viewRindex2),
    path("rindex3/", views.viewRindex3),
    path("rindex4/", views.viewRindex4),
    path("rindex5/", views.viewRindex5),

    path("visit_payment/", views.visitPayment),



# Web Backend====================================================================================

    path('webresume1/',views.viewsWebResume1),
    path('webresume2/',views.viewsWebResume2),
    path('webresume3/',views.viewsWebResume3),
    path('webresume4/',views.viewsWebResume4),
    path('webresume5/',views.viewsWebResume5),
    # path('webvisit1/',views.viewsWebVisit1),
    # path('webvisit2/',views.viewsWebVisit2),
    # path('webvisit3/',views.viewsWebVisit3),
    # path('webvisit4/',views.viewsWebVisit4),
    # path('webinvitation1/',views.webinvitation1),
    # path('webinvitation2/',views.webinvitation2),
    # path('webinvitation3/',views.webinvitation3),


    path('register_details/',views.registerDetails),
    path('user_login_validate/', views.userLoginValidate),
    path('check_recommendations/', views.check_recommendations),
    path('resume_details1/', views.resumeDetails1, name=''),

    path('resume_details_ajax1/', views.resumeDetailsAjax1, name=''),

    path('resume_details2/', views.resumeDetails2, name=''),
    path('resume_details_ajax2/', views.resumeDetailsAjax2, name=''),

    path('resume_details3/', views.resumeDetails3, name=''),
    path('resume_details_ajax3/', views.resumeDetailsAjax3, name=''),

    path('resume_details4/', views.resumeDetails4, name=''),
    path('resume_details_ajax4/', views.resumeDetailsAjax4, name=''),

    path('resume_details5/', views.resumeDetails5, name=''),
    path('resume_details_ajax5/', views.resumeDetailsAjax5, name=''),

    path('adminindex/', views.viewAdminIndex),
    path('manageuser/', views.viewManageUser),
    path('payment/', views.viewPayment),
    path('admin_master/', views.viewAdmin_Master), 

    path('aadmin_master/', views.adminMasterDetails),
    path('get_payment/', views.getPayment),

    path('admin_login/', views.adminLogin),
    path('login_validate/', views.loginValidate),

    path('sales/', views.sales),
    path('profit_details/', views.profitDetails),

    path('post_jobs/', views.viewPost_Jobs), 
    path('job_details/', views.jobDetails), 


    path('logout/', views.Logout),
    
    path('check_user_session/', views.checkUserSession),

    path('forgot_password/', views.forgotPassword),


    path('check_web_email/', views.checkWebEmail),

    path('update_password/', views.updatePassword),

    path('update_forgot_password/', views.webUpdateForgotPassword),

    path("resume_payment/", views.resumePayment),

    path("get_web_jobs/", views.getWebJobs),

    path("web_apply_job/", views.webApplyJob),

    path('applied/', views.viewApplied),
    path('get_applied/', views.getApplied),


]
