from django.db import models
from django.utils.text import slugify


# ==================================================
# 1. SECTION MODEL
# ==================================================

class Section(models.Model):
    """
    Organises visualisations into analytical categories.

    Examples:
    - Univariate Analysis
    - Comparative Analysis
    - Advanced Matplotlib
    - Interactive Charts
    """

    title = models.CharField(max_length=150)

    slug = models.SlugField(
        max_length=170,
        unique=True
    )

    order = models.PositiveIntegerField(default=0)

    short_description = models.TextField(
        blank=True,
        help_text="A short description of this analysis section."
    )

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "Analysis Section"
        verbose_name_plural = "Analysis Sections"

    def __str__(self):
        return self.title


# ==================================================
# 2. VISUALISATION MODEL
# ==================================================

class Visualisation(models.Model):
    """
    Stores individual charts and their interpretations.
    Each visualisation belongs to an analytical section.
    """

    CHART_TYPE_CHOICES = [
        ("histogram", "Histogram"),
        ("kde", "KDE Plot"),
        ("boxplot", "Box Plot"),
        ("countplot", "Count Plot"),
        ("violin", "Violin Plot"),
        ("bar", "Bar Chart"),
        ("grouped_bar", "Grouped Bar Chart"),
        ("scatter", "Scatter Plot"),
        ("heatmap", "Correlation Heatmap"),
        ("line", "Line Chart"),
        ("pie", "Pie Chart"),
        ("donut", "Donut Chart"),
        ("dashboard", "Dashboard"),
        ("sunburst", "Sunburst Chart"),
        ("treemap", "Treemap"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
        related_name="visualisations"
    )

    chart_type = models.CharField(
        max_length=30,
        choices=CHART_TYPE_CHOICES
    )

    image = models.ImageField(
        upload_to="charts/",
        help_text="Upload the exported PNG visualisation."
    )

    interpretation = models.TextField(
        help_text="Explain what the visualisation reveals. Separate paragraphs with line breaks."
    )

    key_finding = models.CharField(
        max_length=300,
        help_text="A short, important finding from this visualisation."
    )

    order = models.PositiveIntegerField(default=0)

    is_featured = models.BooleanField(
        default=False,
        help_text="Display this visualisation on the homepage."
    )

    created_date = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["section__order", "order", "title"]
        verbose_name = "Visualisation"
        verbose_name_plural = "Visualisations"

    def __str__(self):
        return self.title


# ==================================================
# 3. INSIGHT MODEL
# ==================================================

class Insight(models.Model):
    """
    Stores the twelve major findings from the analysis.
    """

    number = models.PositiveIntegerField(
        help_text="Insight number, e.g. 1, 2, 3..."
    )

    title = models.CharField(max_length=200)

    text = models.TextField(
        help_text="Explain the insight and its significance."
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "number"]
        verbose_name = "Key Insight"
        verbose_name_plural = "Key Insights"

    def __str__(self):
        return f"{self.number}. {self.title}"


# ==================================================
# 4. RECOMMENDATION MODEL
# ==================================================

class Recommendation(models.Model):
    """
    Stores business recommendations derived from the analysis.
    """

    PRIORITY_CHOICES = [
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField(
        help_text="Describe the proposed business action."
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default="Medium"
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "Business Recommendation"
        verbose_name_plural = "Business Recommendations"

    def __str__(self):
        return self.title


# ==================================================
# 5. BUSINESS QUESTION MODEL
# ==================================================

class BusinessQuestion(models.Model):
    """
    Stores business intelligence questions and their answers.
    """

    number = models.PositiveIntegerField(
        help_text="Question number."
    )

    question = models.CharField(max_length=300)

    answer = models.TextField(
        help_text="Detailed answer supported by the analysis."
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "number"]
        verbose_name = "Business Intelligence Question"
        verbose_name_plural = "Business Intelligence Questions"

    def __str__(self):
        return f"Q{self.number}: {self.question}"


# ==================================================
# 6. REPORT SECTION MODEL
# ==================================================

class ReportSection(models.Model):
    """
    Stores long-form written content for the report pages.

    Examples:
    - Introduction
    - Data Overview
    - Data Cleaning
    - Conclusion
    """

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True
    )

    body = models.TextField(
        help_text="Write the report content. Paragraph breaks will be preserved."
    )

    image = models.ImageField(
        upload_to="report_sections/",
        blank=True,
        null=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "Report Section"
        verbose_name_plural = "Report Sections"

    def __str__(self):
        return self.title


# ==================================================
# 7. KEY METRIC MODEL
# ==================================================

class KeyMetric(models.Model):
    """
    Stores statistics displayed on the homepage.
    """

    label = models.CharField(
        max_length=100,
        help_text="Example: Total Revenue"
    )

    value = models.CharField(
        max_length=100,
        help_text="Example: 307,587.38"
    )

    note = models.CharField(
        max_length=200,
        blank=True,
        help_text="Optional supporting information."
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "label"]
        verbose_name = "Homepage Metric"
        verbose_name_plural = "Homepage Metrics"

    def __str__(self):
        return f"{self.label}: {self.value}"

