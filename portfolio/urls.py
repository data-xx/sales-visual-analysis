from django.urls import path

from . import views


app_name = "portfolio"


urlpatterns = [

    # ---------------------------------------------
    # HOME
    # ---------------------------------------------

    path(
        "",
        views.home,
        name="home"
    ),


    # ---------------------------------------------
    # PROJECT OVERVIEW
    # ---------------------------------------------

    path(
        "overview/",
        views.overview,
        name="overview"
    ),


    # ---------------------------------------------
    # DATA CLEANING
    # ---------------------------------------------

    path(
        "data-cleaning/",
        views.data_cleaning,
        name="data_cleaning"
    ),


    # ---------------------------------------------
    # VISUALISATION GALLERY
    # ---------------------------------------------

    path(
        "analysis/",
        views.analysis,
        name="analysis"
    ),


    # INDIVIDUAL VISUALISATION
    path(
        "analysis/<slug:slug>/",
        views.visualisation_detail,
        name="visualisation_detail"
    ),


    # ---------------------------------------------
    # KEY INSIGHTS
    # ---------------------------------------------

    path(
        "insights/",
        views.insights,
        name="insights"
    ),


    # ---------------------------------------------
    # BUSINESS INTELLIGENCE QUESTIONS
    # ---------------------------------------------

    path(
        "questions/",
        views.questions,
        name="questions"
    ),


    # ---------------------------------------------
    # BUSINESS RECOMMENDATIONS
    # ---------------------------------------------

    path(
        "recommendations/",
        views.recommendations,
        name="recommendations"
    ),


    # ---------------------------------------------
    # CONCLUSION
    # ---------------------------------------------

    path(
        "conclusion/",
        views.conclusion,
        name="conclusion"
    ),

]
