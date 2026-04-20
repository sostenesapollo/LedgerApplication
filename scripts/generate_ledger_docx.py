import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


def paragraph(text: str, bold: bool = False) -> str:
    if not text:
        return "<w:p/>"
    content = escape(text)
    if bold:
        return (
            "<w:p><w:r><w:rPr><w:b/></w:rPr>"
            f"<w:t xml:space=\"preserve\">{content}</w:t></w:r></w:p>"
        )
    return f"<w:p><w:r><w:t xml:space=\"preserve\">{content}</w:t></w:r></w:p>"


def build_docx(target: Path) -> None:
    lines = [
        ("RS2 Transaction Ledger Application", True),
        ("Project Documentation", False),
        ("", False),
        ("1. Executive Summary", True),
        (
            "This document summarizes the Transaction Ledger fullstack solution built for the RS2 candidate evaluation. "
            "The application provides secure transaction creation and retrieval through a Spring Boot API and a Vue 3 "
            "web interface, with PostgreSQL persistence and Docker-based deployment.",
            False,
        ),
        ("", False),
        ("2. Source Requirement Summary (from 1.pdf)", True),
        (
            "The assignment requires a secure, high-integrity ledger with: transaction creation and audit history APIs, "
            "pagination and date-range filtering, validation, BOLA prevention, migration support, OpenAPI documentation, "
            "Vue 3 frontend authentication and dashboard UX, and full-stack Docker integration.",
            False,
        ),
        ("", False),
        ("3. Implemented Architecture", True),
        ("Backend: Spring Boot 3.3.5, Spring Security (JWT), JPA/Hibernate, Flyway, PostgreSQL, SpringDoc OpenAPI.", False),
        ("Frontend: Vue 3 + TypeScript + Vite + Pinia + Vue Router + Tailwind CSS 4.", False),
        ("Infrastructure: Docker Compose for local orchestration and Railway deployment support.", False),
        ("", False),
        ("4. Backend Functional Coverage", True),
        ("Authentication endpoints: POST /api/auth/register and POST /api/auth/login.", False),
        ("Transaction endpoints: POST /api/transactions and GET /api/transactions (paginated/sortable/filterable).", False),
        ("Validation: positive amount, IBAN format, and DTO-level validation constraints.", False),
        ("Authorization: users can access only their own transactions (BOLA prevention).", False),
        ("Database migration: Flyway scripts maintain schema lifecycle/versioning.", False),
        ("API docs: OpenAPI endpoints available under /v3/api-docs and /swagger-ui.html.", False),
        ("", False),
        ("5. Frontend Functional Coverage", True),
        ("Authentication UI supports login/registration with JWT handling.", False),
        ("Protected routes are guarded with Vue Router navigation logic.", False),
        ("Dashboard shows paginated transaction data with sorting/date filtering.", False),
        ("Create transaction flow includes client-side validation and dynamic refresh.", False),
        ("API calls are centralized in a reusable service layer.", False),
        ("", False),
        ("6. Security and Reliability Notes", True),
        ("JWT-based stateless authentication is implemented on the backend.", False),
        ("Password storage uses BCrypt hashing.", False),
        ("CORS origins are controlled by environment configuration.", False),
        ("Flyway ensures schema consistency during startup.", False),
        ("", False),
        ("7. Run and Verification", True),
        ("Local stack: docker compose up --build", False),
        ("Health endpoint: /actuator/health", False),
        ("API docs: /swagger-ui.html and /v3/api-docs", False),
        ("Frontend production build validated with Vite.", False),
        ("", False),
        ("8. Recommended Enhancements", True),
        ("Add backend unit/integration tests and frontend component/e2e tests.", False),
        ("Introduce CI checks for lint/build/test gates.", False),
        ("Improve deployment observability with explicit runtime diagnostics.", False),
        ("", False),
        ("Prepared for: RS2 Candidate Evaluation", False),
        ("Document date: April 2026", False),
    ]

    body_xml = "".join(paragraph(text, bold) for text, bold in lines)

    document_xml = (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<w:document xmlns:wpc=\"http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas\" "
        "xmlns:mc=\"http://schemas.openxmlformats.org/markup-compatibility/2006\" "
        "xmlns:o=\"urn:schemas-microsoft-com:office:office\" "
        "xmlns:r=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships\" "
        "xmlns:m=\"http://schemas.openxmlformats.org/officeDocument/2006/math\" "
        "xmlns:v=\"urn:schemas-microsoft-com:vml\" "
        "xmlns:wp14=\"http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing\" "
        "xmlns:wp=\"http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing\" "
        "xmlns:w10=\"urn:schemas-microsoft-com:office:word\" "
        "xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\" "
        "xmlns:w14=\"http://schemas.microsoft.com/office/word/2010/wordml\" "
        "xmlns:wpg=\"http://schemas.microsoft.com/office/word/2010/wordprocessingGroup\" "
        "xmlns:wpi=\"http://schemas.microsoft.com/office/word/2010/wordprocessingInk\" "
        "xmlns:wne=\"http://schemas.microsoft.com/office/2006/wordml\" "
        "xmlns:wps=\"http://schemas.microsoft.com/office/word/2010/wordprocessingShape\" "
        "mc:Ignorable=\"w14 wp14\">"
        "<w:body>"
        f"{body_xml}"
        "<w:sectPr><w:pgSz w:w=\"12240\" w:h=\"15840\"/>"
        "<w:pgMar w:top=\"1440\" w:right=\"1440\" w:bottom=\"1440\" w:left=\"1440\" "
        "w:header=\"708\" w:footer=\"708\" w:gutter=\"0\"/></w:sectPr>"
        "</w:body></w:document>"
    )

    content_types_xml = (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Types xmlns=\"http://schemas.openxmlformats.org/package/2006/content-types\">"
        "<Default Extension=\"rels\" ContentType=\"application/vnd.openxmlformats-package.relationships+xml\"/>"
        "<Default Extension=\"xml\" ContentType=\"application/xml\"/>"
        "<Override PartName=\"/word/document.xml\" "
        "ContentType=\"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml\"/>"
        "</Types>"
    )

    rels_xml = (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\">"
        "<Relationship Id=\"rId1\" "
        "Type=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument\" "
        "Target=\"word/document.xml\"/>"
        "</Relationships>"
    )

    doc_rels_xml = (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\"/>"
    )

    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types_xml)
        archive.writestr("_rels/.rels", rels_xml)
        archive.writestr("word/document.xml", document_xml)
        archive.writestr("word/_rels/document.xml.rels", doc_rels_xml)


if __name__ == "__main__":
    output_path = Path.cwd() / "LedgerApplication.docx"
    build_docx(output_path)
    print(output_path)
