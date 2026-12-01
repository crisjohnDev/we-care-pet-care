
from django.urls import path
from . import views

urlpatterns = [
    path(
        "customer-dashboard/",
        views.customer_dashboard,
        name="customer-dashboard"
    ),

    path(
        "chat/new/",
        views.new_chat,
        name="new_chat"
    ),

    path(
        "chat/<int:session_id>/",
        views.chat_session,
        name="chat_session"
    ),
    path(
        "chat/new/send/",
        views.send_message,
        name="send_new_message"
    ),

    path(
        "chat/<int:session_id>/send/",
        views.send_message,
        name="send_message"
    ),

    path(
        "chat/<int:session_id>/pin/",
        views.toggle_pin_chat,
        name="toggle_pin_chat"
    ),

    path(
        "chat/<int:session_id>/delete/",
        views.delete_chat,
        name="delete_chat"
    ),

    path(
        "logout/",
        views.customer_logout,
        name="customer_logout"
    ),
    path(
        "profile/",
        views.view_profile,
        name="view_profile"
    ),
    path(
        "profile/",
        views.view_profile,
        name="view-profile",
    ),
    path(
        "profile/dogs/add/",
        views.add_dog,
        name="add-dog",
    ),
    path(
        "profile/dogs/<int:dog_id>/edit/",
        views.edit_dog,
        name="edit-dog",
    ),
    path(
        "profile/dogs/<int:dog_id>/delete/",
        views.delete_dog,
        name="delete-dog",
    ),
path("contact/", views.contact_us, name="contact_us"),
]
