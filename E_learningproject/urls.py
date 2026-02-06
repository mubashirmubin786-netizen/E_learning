from django.contrib import admin
from django.urls import path
from instructorapp import views as instructorView
from studentapp import views as studentview

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('instructor/register',instructorView.InstructorCreateView.as_view(),name='instructor'),

    path('student/home',studentview.StudentHome.as_view(),name='student-home'),
    path('course/detail/<int:id>',studentview.CourseDetail.as_view(),name='course-detail'),
    path('student/register',studentview.StudentRegister.as_view(),name='student-register'),
    path('',studentview.StudentLogin.as_view(),name='student-login'),
    path('student/addtocart<int:id>',studentview.AddToCart.as_view(),name='addtocart'),
    path('student/logout',studentview.Logout.as_view(),name='logout'),
    path('student/cart',studentview.ViewCart.as_view(),name='cart'),
    path('cart/delete/<int:id>',studentview.CartDelete.as_view(),name='delete-cart'),
    path('cart/order',studentview.checkOutView.as_view(),name='order'),
    path('cart/confirm',studentview.PaymentConfirm.as_view(),name='order-confirm'),
    path('mycourses',studentview.MyCourses.as_view(),name='mycourses'),
    path('coursedetail',studentview.MyCourses.as_view(),name='mycourses'),
    path('lesson',studentview.LessonView.as_view(),name='lesson'),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)