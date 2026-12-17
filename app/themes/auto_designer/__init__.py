"""
Auto Designer — analyzes a document's actual content and generates a
bespoke visual design for it: color palette, typography, capitalization
treatment, and targeted structural CSS, instead of picking from a fixed
list of preset themes.

This package is organized for scale:
  fiction/     one file per fiction genre family (fantasy, horror, mystery, ...)
  nonfiction/  one file per document register (corporate, academic, legal, ...)
  modifiers/   subgenre/aesthetic flavors (cozy, grimdark, noir, dark academia, ...)
               that layer onto a resolved base genre
  food/        recipe moods (comforting, bold & fiery, elegant, ...) — recipes
               don't really have "genres," so this is mood/character instead

Adding a new genre, subgenre modifier, or food mood is just adding one
small file to the right folder — see registry.py for the auto-discovery
mechanism. Nothing else in the codebase needs to change.

Public API (used by pipeline.py / app_server.py):
    design(doc) -> {properties, elements, custom_css, profile, field_labels}
    apply_field_labels(html, labels) -> str
    to_pptx_palette(design_result) -> dict
"""

from app.themes.auto_designer.engine import design, apply_field_labels, to_pptx_palette, to_docx_palette

__all__ = ["design", "apply_field_labels", "to_pptx_palette", "to_docx_palette"]
