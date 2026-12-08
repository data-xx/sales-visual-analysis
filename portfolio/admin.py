# Register your models here.
from django.contrib import admin
from django.utils.html import format_html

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
# 1. SECTION ADMIN
# ==================================================

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "slug",
        "order",
        "visualisation_count",
    )

    list_editable = ("order",)

    search_fields = (
        "title",
        "short_description",
        "slug",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    ordering = ("order", "title")

    def visualisation_count(self, obj):
        return obj.visualisations.count()

    visualisation_count.short_description = "Charts"


# ==================================================
# 2. VISUALISATION ADMIN
# ==================================================

@admin.register(Visualisation)
class VisualisationAdmin(admin.ModelAdmin):

    list_display = (
        "thumbnail",
        "title",
        "section",
        "chart_type",
        "is_featured",
        "order",
        "created_date",
    )

    list_editable = (
        "is_featured",
        "order",
    )

    list_display_links = (
        "title",
    )

    list_filter = (
        "section",
        "chart_type",
        "is_featured",
        "created_date",
    )

    search_fields = (
        "title",
        "key_finding",
        "interpretation",
        "section__title",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    ordering = (
        "section__order",
        "order",
        "title",
    )

    readonly_fields = (
        "image_preview",
        "created_date",
    )

    fieldsets = (
        (
            "Visualisation Details",
            {
                "fields": (
                    "title",
                    "slug",
                    "section",
                    "chart_type",
                    "order",
                )
            }
        ),
        (
            "Chart Image",
            {
                "fields": (
                    "image",
                    "image_preview",
                )
            }
        ),
        (
            "Analysis and Interpretation",
            {
                "fields": (
                    "key_finding",
                    "interpretation",
                )
            }
        ),
        (
            "Display Settings",
            {
                "fields": (
                    "is_featured",
                    "created_date",
                )
            }
        ),
    )

    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="85" height="55" '
                'style="object-fit: contain; border: 1px solid #ddd;" />',
                obj.image.url
            )

        return "No image"

    thumbnail.short_description = "Preview"

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 500px; '
                'max-height: 350px; object-fit: contain;" />',
                obj.image.url
            )

        return "No image uploaded"

    image_preview.short_description = "Current image"


# ==================================================
# 3. INSIGHT ADMIN
# ==================================================

@admin.register(Insight)
class InsightAdmin(admin.ModelAdmin):

    list_display = (
        "number",
        "title",
        "order",
    )

    list_editable = ("order",)

    list_display_links = ("title",)

    search_fields = (
        "title",
        "text",
    )

    ordering = ("order", "number")


# ==================================================
# 4. RECOMMENDATION ADMIN
# ==================================================

@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "priority",
        "order",
    )

    list_editable = (
        "priority",
        "order",
    )

    list_filter = (
        "priority",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = ("order", "title")


# ==================================================
# 5. BUSINESS QUESTION ADMIN
# ==================================================

@admin.register(BusinessQuestion)
class BusinessQuestionAdmin(admin.ModelAdmin):

    list_display = (
        "number",
        "question",
        "order",
    )

    list_editable = ("order",)

    list_display_links = ("question",)

    search_fields = (
        "question",
        "answer",
    )

    ordering = ("order", "number")


# ==================================================
# 6. REPORT SECTION ADMIN
# ==================================================

@admin.register(ReportSection)
class ReportSectionAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "slug",
        "order",
        "thumbnail",
    )

    list_editable = ("order",)

    list_filter = (
        "order",
    )

    search_fields = (
        "title",
        "slug",
        "body",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    readonly_fields = (
        "image_preview",
    )

    fieldsets = (
        (
            "Report Information",
            {
                "fields": (
                    "title",
                    "slug",
                    "order",
                )
            }
        ),
        (
            "Report Content",
            {
                "fields": (
                    "body",
                )
            }
        ),
        (
            "Optional Image",
            {
                "fields": (
                    "image",
                    "image_preview",
                )
            }
        ),
    )

    ordering = ("order", "title")

    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="75" height="50" '
                'style="object-fit: contain;" />',
                obj.image.url
            )

        return "No image"

    thumbnail.short_description = "Preview"

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 450px; '
                'max-height: 300px; object-fit: contain;" />',
                obj.image.url
            )

        return "No image uploaded"

    image_preview.short_description = "Current image"


# ==================================================
# 7. KEY METRIC ADMIN
# ==================================================

@admin.register(KeyMetric)
class KeyMetricAdmin(admin.ModelAdmin):

    list_display = (
        "label",
        "value",
        "note",
        "order",
    )

    list_editable = ("order",)

    search_fields = (
        "label",
        "value",
        "note",
    )

    ordering = ("order", "label")

