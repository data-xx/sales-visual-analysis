from django.shortcuts import render, get_object_or_404
from django.db.models import Prefetch

from .models import (
    Section,
    Visualisation,
    Insight,
    Recommendation,
    BusinessQuestion,
    ReportSection,
    KeyMetric,
)


# ==================================================
# 1. HOMEPAGE
# ==================================================

def home(request):
    """
    Displays the main project homepage.

    Includes:
    - Project introduction
    - Homepage statistics
    - Featured visualisations
    - Analysis sections
    """

    metrics = KeyMetric.objects.all()

    featured_visualisations = (
        Visualisation.objects
        .filter(is_featured=True)
        .select_related("section")
        .order_by("section__order", "order")[:6]
    )

    sections = Section.objects.all()

    context = {
        "metrics": metrics,
        "featured_visualisations": featured_visualisations,
        "sections": sections,
    }

    return render(
        request,
        "portfolio/home.html",
        context
    )


# ==================================================
# 2. PROJECT OVERVIEW
# ==================================================

def overview(request):
    """
    Displays the project introduction and dataset overview.
    """

    introduction = ReportSection.objects.filter(
        slug="introduction"
    ).first()

    data_overview = ReportSection.objects.filter(
        slug="data-overview"
    ).first()

    # Dataset structure and expected data types
    dataset_columns = [
        {"name": "Invoice ID", "data_type": "Object"},
        {"name": "Branch", "data_type": "Object"},
        {"name": "City", "data_type": "Object"},
        {"name": "Customer type", "data_type": "Object"},
        {"name": "Gender", "data_type": "Object"},
        {"name": "Product line", "data_type": "Object"},
        {"name": "Unit price", "data_type": "Float64"},
        {"name": "Quantity", "data_type": "Int64"},
        {"name": "Tax 5%", "data_type": "Float64"},
        {"name": "Sales", "data_type": "Float64"},
        {"name": "Date", "data_type": "Date"},
        {"name": "Time", "data_type": "Time"},
        {"name": "Payment", "data_type": "Object"},
        {"name": "cogs", "data_type": "Float64"},
        {"name": "gross margin percentage", "data_type": "Float64"},
        {"name": "gross income", "data_type": "Float64"},
        {"name": "Rating", "data_type": "Float64"},
    ]

    context = {
        "introduction": introduction,
        "data_overview": data_overview,
        "dataset_columns": dataset_columns,
    }

    return render(
        request,
        "portfolio/overview.html",
        context
    )


# ==================================================
# 3. DATA CLEANING
# ==================================================

def data_cleaning(request):
    """
    Displays the data cleaning methodology and quality issues.
    """

    cleaning_section = ReportSection.objects.filter(
        slug="data-cleaning"
    ).first()

    context = {
        "cleaning_section": cleaning_section,
    }

    return render(
        request,
        "portfolio/data_cleaning.html",
        context
    )


# ==================================================
# 4. VISUALISATION GALLERY
# ==================================================

def analysis(request):
    """
    Displays all visualisations grouped by analytical section.

    Supports filtering using a section query parameter.

    Example:
    /analysis/?section=univariate-analysis
    """

    sections = Section.objects.prefetch_related(
        Prefetch(
            "visualisations",
            queryset=Visualisation.objects.order_by("order", "title")
        )
    )

    selected_section = request.GET.get("section", "").strip()

    if selected_section:
        selected_section_obj = get_object_or_404(
            Section,
            slug=selected_section
        )

        visualisations = (
            Visualisation.objects
            .filter(section=selected_section_obj)
            .select_related("section")
            .order_by("order", "title")
        )

        # Only show the selected section
        sections = sections.filter(
            pk=selected_section_obj.pk
        )

    else:
        selected_section_obj = None

        visualisations = (
            Visualisation.objects
            .select_related("section")
            .order_by(
                "section__order",
                "order",
                "title"
            )
        )

    context = {
        "sections": sections,
        "visualisations": visualisations,
        "selected_section": selected_section_obj,
        "selected_section_slug": selected_section,
    }

    return render(
        request,
        "portfolio/analysis.html",
        context
    )


# ==================================================
# 5. INDIVIDUAL VISUALISATION
# ==================================================

def visualisation_detail(request, slug):
    """
    Displays an individual visualisation.

    Includes:
    - Chart image
    - Chart title
    - Chart type
    - Interpretation
    - Key finding
    - Previous and next navigation
    """

    visualisation = get_object_or_404(
        Visualisation.objects.select_related("section"),
        slug=slug
    )

    # Retrieve visualisations belonging to the same section




from django.shortcuts import render, get_object_or_404
from django.db.models import Prefetch

from .models import (
    Section,
    Visualisation,
    Insight,
    Recommendation,
    BusinessQuestion,
    ReportSection,
    KeyMetric,
)


# ==================================================
# 1. HOMEPAGE
# ==================================================

def home(request):

    metrics = KeyMetric.objects.all()

    featured_visualisations = (
        Visualisation.objects
        .filter(is_featured=True)
        .select_related("section")
        .order_by("section__order", "order")[:6]
    )

    sections = Section.objects.all()

    context = {
        "metrics": metrics,
        "featured_visualisations": featured_visualisations,
        "sections": sections,
    }

    return render(request, "portfolio/home.html", context)


# ==================================================
# 2. PROJECT OVERVIEW
# ==================================================

def overview(request):

    introduction = ReportSection.objects.filter(
        slug="introduction"
    ).first()

    data_overview = ReportSection.objects.filter(
        slug="data-overview"
    ).first()

    dataset_columns = [
        {"name": "Invoice ID", "data_type": "Object"},
        {"name": "Branch", "data_type": "Object"},
        {"name": "City", "data_type": "Object"},
        {"name": "Customer type", "data_type": "Object"},
        {"name": "Gender", "data_type": "Object"},
        {"name": "Product line", "data_type": "Object"},
        {"name": "Unit price", "data_type": "Float64"},
        {"name": "Quantity", "data_type": "Int64"},
        {"name": "Tax 5%", "data_type": "Float64"},
        {"name": "Sales", "data_type": "Float64"},
        {"name": "Date", "data_type": "Date"},
        {"name": "Time", "data_type": "Time"},
        {"name": "Payment", "data_type": "Object"},
        {"name": "cogs", "data_type": "Float64"},
        {"name": "gross margin percentage", "data_type": "Float64"},
        {"name": "gross income", "data_type": "Float64"},
        {"name": "Rating", "data_type": "Float64"},
    ]

    context = {
        "introduction": introduction,
        "data_overview": data_overview,
        "dataset_columns": dataset_columns,
    }

    return render(request, "portfolio/overview.html", context)


# ==================================================
# 3. DATA CLEANING
# ==================================================

def data_cleaning(request):

    cleaning_section = ReportSection.objects.filter(
        slug="data-cleaning"
    ).first()

    context = {
        "cleaning_section": cleaning_section,
    }

    return render(
        request,
        "portfolio/data_cleaning.html",
        context
    )


# ==================================================
# 4. VISUALISATION GALLERY
# ==================================================

def analysis(request):

    selected_section_slug = request.GET.get(
        "section", ""
    ).strip()

    sections = Section.objects.prefetch_related(
        Prefetch(
            "visualisations",
            queryset=Visualisation.objects.order_by(
                "order", "title"
            )
        )
    )

    if selected_section_slug:

        selected_section = get_object_or_404(
            Section,
            slug=selected_section_slug
        )

        sections = sections.filter(
            pk=selected_section.pk
        )

    else:

        selected_section = None

    context = {
        "sections": sections,
        "selected_section": selected_section,
        "selected_section_slug": selected_section_slug,
    }

    return render(
        request,
        "portfolio/analysis.html",
        context
    )


# ==================================================
# 5. INDIVIDUAL VISUALISATION
# ==================================================

def visualisation_detail(request, slug):

    visualisation = get_object_or_404(
        Visualisation.objects.select_related("section"),
        slug=slug
    )

    # Retrieve all visualisations in the same section.
    section_visualisations = list(
        Visualisation.objects.filter(
            section=visualisation.section
        ).order_by("order", "title")
    )

    current_index = next(
        (
            index
            for index, item in enumerate(section_visualisations)
            if item.pk == visualisation.pk
        ),
        None
    )

    previous_visualisation = None
    next_visualisation = None

    if current_index is not None:

        if current_index > 0:
            previous_visualisation = section_visualisations[
                current_index - 1
            ]

        if current_index < len(section_visualisations) - 1:
            next_visualisation = section_visualisations[
                current_index + 1
            ]

    context = {
        "visualisation": visualisation,
        "previous_visualisation": previous_visualisation,
        "next_visualisation": next_visualisation,
    }

    return render(
        request,
        "portfolio/visualisation_detail.html",
        context
    )


# ==================================================
# 6. KEY INSIGHTS
# ==================================================

def insights(request):

    all_insights = Insight.objects.all()

    context = {
        "insights": all_insights,
    }

    return render(
        request,
        "portfolio/insights.html",
        context
    )


# ==================================================
# 7. BUSINESS INTELLIGENCE QUESTIONS
# ==================================================

def questions(request):

    all_questions = BusinessQuestion.objects.all()

    context = {
        "questions": all_questions,
    }

    return render(
        request,
        "portfolio/questions.html",
        context
    )


# ==================================================
# 8. BUSINESS RECOMMENDATIONS
# ==================================================

def recommendations(request):

    all_recommendations = Recommendation.objects.all()

    context = {
        "recommendations": all_recommendations,
    }

    return render(
        request,
        "portfolio/recommendations.html",
        context
    )


# ==================================================
# 9. CONCLUSION
# ==================================================

def conclusion(request):

    conclusion_section = ReportSection.objects.filter(
        slug="conclusion"
    ).first()

    context = {
        "conclusion_section": conclusion_section,
    }

    return render(
        request,
        "portfolio/conclusion.html",
        context
    )

# ==================================================
# 10. CUSTOM 404 PAGE
# ==================================================

def custom_404(request, exception):

    return render(
        request,
        "portfolio/404.html",
        status=404
    )

   