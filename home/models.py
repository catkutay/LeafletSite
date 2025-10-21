from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel


class HomePage(Page):
    banner_title = models.CharField(max_length=255, blank=True, null=True)
    intro = RichTextField(blank=True)
    story_section = RichTextField(blank=True)
    about_section = RichTextField(blank=True)
    thank_you_text = RichTextField(blank=True)

    # Images
    banner_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+"
    )
    before_restoration_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+"
    )
    after_restoration_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+"
    )

    content_panels = Page.content_panels + [
        FieldPanel("banner_title"),
        FieldPanel("intro"),
        FieldPanel("story_section"),
        FieldPanel("about_section"),
        FieldPanel("thank_you_text"),
        FieldPanel("banner_image"),
        FieldPanel("before_restoration_image"),
        FieldPanel("after_restoration_image"),
    ]

    # ✅ Template file to render this page
    template = "home/home_page.html"
