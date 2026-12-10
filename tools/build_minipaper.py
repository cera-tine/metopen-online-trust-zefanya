# -*- coding: utf-8 -*-
"""
Membangun mini paper Metopen (Online Trust -> Purchase Intention) dalam format
UNDIP: A4, Times New Roman 12, spasi 1,5, margin kiri 4 cm, atas 4 cm,
kanan 3 cm, bawah 3 cm.

Jalankan dari root repo:
    python tools/build_minipaper.py
Output:
    Mini_Paper_Zefanya_OnlineTrust.docx
"""
import os

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Mini_Paper_Zefanya_OnlineTrust.docx")
FIG_MODEL = os.path.join(ROOT, "figures", "kerangka_pemikiran.png")
FIG_PLS = os.path.join(ROOT, "pls_output", "model_smartpls.png")

FONT = "Times New Roman"

# --------------------------------------------------------------------------- #
# Helper format
# --------------------------------------------------------------------------- #
def set_run_font(run, size=12, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT)


def set_style_font(style, size=12, bold=False, italic=False,
                   align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.5,
                   before=0, after=0, keep_next=False, indent=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT)
    pf = style.paragraph_format
    pf.alignment = align
    pf.line_spacing = line
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = keep_next
    if indent is not None:
        pf.first_line_indent = Cm(indent)


def body(text, indent=True, after=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         size=12, bold=False, italic=False, left=None):
    p = doc.add_paragraph()
    p.style = doc.styles["Normal"]
    p.paragraph_format.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    if left is not None:
        p.paragraph_format.left_indent = Cm(left)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def numbered(items, left=1.25):
    for i, item in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Cm(left + 0.75)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        run = p.add_run(f"{i}. ")
        set_run_font(run)
        run = p.add_run(item)
        set_run_font(run)


def heading(level, text, page_break=False):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.alignment = (
        WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0 if level == 1 else 12)
    p.paragraph_format.space_after = Pt(12 if level == 1 else 6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, size=12, bold=True)
    return p


def caption(text, before=12, after=3):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, size=11, bold=True)
    return p


def source_note(text="Sumber: Hasil pengolahan data (2026)"):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_run_font(run, size=9, italic=True)


def shade(cell, hexcolor="D9D9D9"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def table(headers, rows, widths=None, font_size=10, align_first_left=True,
          header_shade="D9D9D9", center_cols=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    set_repeat_header(hdr)
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ""
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        run = p.add_run(h)
        set_run_font(run, size=font_size, bold=True)
        shade(cell, header_shade)
    for r in rows:
        cells = t.add_row().cells
        for i, val in enumerate(r):
            cell = cells[i]
            cell.text = ""
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            if i == 0 and align_first_left:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            elif center_cols and i in center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            run = p.add_run(str(val))
            set_run_font(run, size=font_size)
    if widths:
        total = sum(widths)
        scaled = [w * 14.0 / total for w in widths]
        for i, w in enumerate(scaled):
            t.columns[i].width = Cm(w)
        for row in t.rows:
            for i, w in enumerate(scaled):
                row.cells[i].width = Cm(w)
    return t


def figure(path, caption_text, width_cm=14.0):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.add_run().add_picture(path, width=Cm(width_cm))
    p2 = doc.add_paragraph()
    p2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.line_spacing = 1.0
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(12)
    run = p2.add_run(caption_text)
    set_run_font(run, size=11)


def screenshot_slot(path, caption_text, hint, height_cm=9.0, width_cm=13.0):
    """Sisipkan gambar jika tersedia; jika belum, tampilkan kotak placeholder."""
    if os.path.exists(path):
        figure(path, caption_text, width_cm=width_cm)
        return
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    row = t.rows[0]
    row.height = Cm(height_cm)
    cell = row.cells[0]
    cell.width = Cm(14.0)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(hint)
    set_run_font(run, size=10, italic=True)
    p2 = doc.add_paragraph()
    p2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.line_spacing = 1.0
    p2.paragraph_format.space_before = Pt(3)
    p2.paragraph_format.space_after = Pt(12)
    run = p2.add_run(caption_text)
    set_run_font(run, size=11)


def add_field(paragraph, instr, placeholder=""):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = instr
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    text_el = OxmlElement("w:t")
    text_el.text = placeholder
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr_el)
    run._r.append(fld_sep)
    run._r.append(text_el)
    run._r.append(fld_end)


def page_numbering(section, start=1):
    sectPr = section._sectPr
    pg = sectPr.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType")
        sectPr.append(pg)
    pg.set(qn("w:start"), str(start))


# --------------------------------------------------------------------------- #
# Dokumen
# --------------------------------------------------------------------------- #
doc = Document()

# Minta Word memperbarui field (nomor halaman dan daftar isi) saat dokumen dibuka
_settings = doc.settings.element
_update = OxmlElement("w:updateFields")
_update.set(qn("w:val"), "true")
_settings.find(qn("w:compat")).addprevious(_update)

normal = doc.styles["Normal"]
set_style_font(normal, size=12, line=1.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

for lvl in (1, 2, 3):
    st = doc.styles[f"Heading {lvl}"]
    set_style_font(st, size=12, bold=True, line=1.5,
                   align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)

# Halaman: A4, margin kiri 4 cm, atas 4 cm, kanan 3 cm, bawah 3 cm
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.left_margin = Cm(4.0)
sec.right_margin = Cm(3.0)
sec.top_margin = Cm(4.0)
sec.bottom_margin = Cm(3.0)
sec.footer_distance = Cm(1.5)

# ======================= COVER =======================
def cover_line(text, size=12, bold=False, before=0, after=0):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p

cover_line("MINI PAPER", size=14, bold=True, before=0)
cover_line("METODOLOGI PENELITIAN", size=12, bold=True, after=48)
cover_line("THE INFLUENCE OF ONLINE TRUST ON CUSTOMER", size=14, bold=True)
cover_line("PURCHASE INTENTION: THE MEDIATING ROLE OF", size=14, bold=True)
cover_line("CUSTOMER SATISFACTION AND BRAND IMAGE", size=14, bold=True, after=60)
cover_line("Disusun untuk Memenuhi Tugas Mata Kuliah", size=12)
cover_line("Metodologi Penelitian", size=12, after=36)
cover_line("Disusun oleh:", size=12, after=6)
cover_line("Zefanya Heka Herista", size=12, bold=True)
cover_line("NIM 12010224140086", size=12)
cover_line("Kelas C", size=12, after=60)
cover_line("FAKULTAS EKONOMIKA DAN BISNIS", size=12, bold=True)
cover_line("UNIVERSITAS DIPONEGORO", size=12, bold=True)
cover_line("SEMARANG", size=12, bold=True)
cover_line("2026", size=12, bold=True)

# Section 2: badan naskah, mulai nomor halaman 1
body_sec = doc.add_section(WD_SECTION.NEW_PAGE)
body_sec.page_width = Cm(21.0)
body_sec.page_height = Cm(29.7)
body_sec.left_margin = Cm(4.0)
body_sec.right_margin = Cm(3.0)
body_sec.top_margin = Cm(4.0)
body_sec.bottom_margin = Cm(3.0)
body_sec.footer_distance = Cm(1.5)
body_sec.footer.is_linked_to_previous = False
page_numbering(body_sec, start=1)

fp = body_sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fp.paragraph_format.space_before = Pt(0)
fp.paragraph_format.space_after = Pt(0)
add_field(fp, " PAGE ", "1")

# ======================= ABSTRAK =======================
heading(1, "ABSTRAK")
body(
    "Penelitian ini menganalisis pengaruh online trust, e-service quality, dan "
    "perceived security terhadap purchase intention konsumen e-commerce dengan "
    "customer satisfaction dan brand image sebagai variabel mediasi. Model "
    "konseptual terdiri atas enam konstruk reflektif dengan 30 indikator yang "
    "diukur menggunakan skala 1–10 dan delapan hipotesis. Data simulasi dari 200 "
    "responden dianalisis menggunakan dua pendekatan structural equation "
    "modeling, yaitu covariance-based SEM (AMOS) dan partial least squares SEM "
    "(SmartPLS). Hasil penelitian menunjukkan bahwa enam dari delapan hipotesis "
    "diterima. Online trust berpengaruh positif signifikan terhadap customer "
    "satisfaction (β = 0,385; p < 0,001) dan brand image (β = 0,206; p = 0,001); "
    "customer satisfaction berpengaruh positif signifikan terhadap brand image "
    "(β = 0,424; p < 0,001) dan purchase intention (β = 0,329; p < 0,001); serta "
    "brand image berpengaruh positif signifikan terhadap purchase intention "
    "(β = 0,380; p < 0,001). Sebaliknya, e-service quality tidak berpengaruh "
    "signifikan terhadap customer satisfaction (p = 0,482) dan perceived security "
    "tidak berpengaruh langsung terhadap purchase intention (p = 0,893); pengaruh "
    "perceived security sepenuhnya berjalan melalui customer satisfaction. "
    "Temuan ini menegaskan peran ganda customer satisfaction dan brand image "
    "sebagai mekanisme yang menghubungkan online trust dengan niat beli, serta "
    "konsistensi hasil CB-SEM dan PLS-SEM. Dataset yang digunakan merupakan data "
    "simulasi untuk keperluan latihan analisis, sehingga temuan tidak dimaksudkan "
    "sebagai generalisasi empiris.",
    indent=False,
)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(12)
p.paragraph_format.line_spacing = 1.5
run = p.add_run("Kata kunci: ")
set_run_font(run, bold=True)
run = p.add_run("online trust; e-service quality; perceived security; customer "
                "satisfaction; brand image; purchase intention; SEM")
set_run_font(run, italic=True)

heading(1, "ABSTRACT", page_break=True)
body(
    "This study examines the effects of online trust, e-service quality, and "
    "perceived security on e-commerce customers’ purchase intention, with "
    "customer satisfaction and brand image as mediating variables. The conceptual "
    "model comprises six reflective constructs measured by 30 indicators on a "
    "1–10 scale and eight hypotheses. Simulated data from 200 respondents were "
    "analyzed using two structural equation modeling approaches: covariance-based SEM "
    "(AMOS) and partial least squares SEM (SmartPLS). The results show that six "
    "of eight hypotheses are supported. Online trust positively and significantly "
    "affects customer satisfaction (β = 0.385; p < 0.001) and brand image "
    "(β = 0.206; p = 0.001); customer satisfaction positively and significantly "
    "affects brand image (β = 0.424; p < 0.001) and purchase intention "
    "(β = 0.329; p < 0.001); and brand image positively and significantly affects "
    "purchase intention (β = 0.380; p < 0.001). In contrast, e-service quality "
    "has no significant effect on customer satisfaction (p = 0.482), and "
    "perceived security has no direct effect on purchase intention (p = 0.893); "
    "its influence is fully mediated by customer satisfaction. These findings "
    "highlight the dual mediating role of customer satisfaction and brand image "
    "in linking online trust to purchase intention and confirm the consistency of "
    "CB-SEM and PLS-SEM results. The dataset is simulated for analytical "
    "training purposes, so the findings are not intended as empirical "
    "generalizations.",
    indent=False,
)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(12)
p.paragraph_format.line_spacing = 1.5
run = p.add_run("Keywords: ")
set_run_font(run, bold=True)
run = p.add_run("online trust; e-service quality; perceived security; customer "
                "satisfaction; brand image; purchase intention; SEM")
set_run_font(run, italic=True)

# ======================= DAFTAR ISI =======================
heading(1, "DAFTAR ISI", page_break=True)
toc_p = doc.add_paragraph()
toc_p.paragraph_format.line_spacing = 1.5
add_field(toc_p, ' TOC \\o "1-2" \\h \\z \\u ',
          "Klik kanan di sini lalu pilih Update Field untuk memuat daftar isi.")

# ======================= BAB I =======================
heading(1, "BAB I\nPENDAHULUAN", page_break=True)

heading(2, "1.1 Latar Belakang Masalah")
body(
    "Perkembangan ekonomi digital telah mengubah cara konsumen memenuhi "
    "kebutuhannya. Platform e-commerce kini menjadi kanal utama untuk mencari "
    "informasi, membandingkan harga, dan melakukan transaksi. Berbeda dengan "
    "toko fisik, konsumen tidak dapat memeriksa barang secara langsung, tidak "
    "dapat bertatap muka dengan penjual, dan harus menyerahkan data pribadi serta "
    "data pembayaran melalui jaringan. Kondisi ini menciptakan ketidakpastian "
    "yang lebih tinggi sehingga keputusan pembelian sangat bergantung pada "
    "isyarat yang diberikan platform, terutama kepercayaan konsumen."
)
body(
    "Kepercayaan (trust) dipandang sebagai landasan transaksi daring karena "
    "mampu menurunkan persepsi risiko dan ketidakpastian yang melekat pada "
    "pertukaran jarak jauh (Qalati et al., 2021). Konsumen yang percaya pada "
    "platform lebih bersedia menerima risiko yang tidak dapat dihindari dan lebih "
    "terbuka untuk melakukan pembelian. Namun, kepercayaan tidak secara otomatis "
    "berubah menjadi niat beli. Literatur pemasaran menunjukkan bahwa "
    "kepercayaan bekerja melalui evaluasi afektif dan kognitif, antara lain "
    "kepuasan dan citra merek, yang kemudian mendorong niat berperilaku "
    "(Ruanguttamanun & Peemanee, 2022; Iffan et al., 2024)."
)
body(
    "Selain kepercayaan, dua anteseden lain yang sering diteliti adalah "
    "kualitas layanan elektronik (e-service quality) dan persepsi keamanan "
    "(perceived security). Kualitas layanan mencerminkan evaluasi konsumen "
    "terhadap kecepatan respons, akurasi, kemudahan penggunaan, dan dukungan "
    "purna jual platform (Rita et al., 2019; Purnamasari & Suryandari, 2023), "
    "sedangkan persepsi keamanan mencerminkan keyakinan bahwa data pribadi dan "
    "transaksi terlindungi dari penyalahgunaan (Melissa & Laulita, 2024). "
    "Bukti empiris mengenai kedua anteseden tersebut belum sepenuhnya konsisten. "
    "Sebagian studi menemukan pengaruh langsung yang signifikan, sementara studi "
    "lain menunjukkan bahwa pengaruhnya terutama bekerja melalui mediasi "
    "kepuasan dan kepercayaan (Iffan et al., 2024; Sunyoto et al., 2024). "
    "Bahkan, Melani dan Hamid (2023) tidak menemukan pengaruh langsung online "
    "trust terhadap niat beli konsumen Generasi Z, yang mengindikasikan bahwa "
    "kepercayaan cenderung bekerja melalui mekanisme perantara."
)
body(
    "Ketidakkonsistenan tersebut membuka celah penelitian. Pertama, sebagian "
    "besar studi menguji kepercayaan sebagai prediktor langsung niat beli, "
    "sedangkan pengujian simultan kepuasan dan citra merek sebagai dua mekanisme "
    "mediasi masih jarang dilakukan (Iffan et al., 2024; Windyaswara & Cokki, "
    "2024). Kedua, konteks Indonesia sebagai pasar e-commerce yang besar masih "
    "relatif sedikit diteliti dengan model yang menggabungkan kepercayaan, "
    "kualitas layanan, keamanan, kepuasan, dan citra merek secara bersamaan. "
    "Ketiga, dari sisi metodologis, studi yang membandingkan hasil covariance-"
    "based SEM (CB-SEM) dan partial least squares SEM (PLS-SEM) pada dataset "
    "yang sama masih terbatas, padahal kedua pendekatan memiliki asumsi dan "
    "tujuan yang berbeda (Hair et al., 2019)."
)
body(
    "Berdasarkan uraian tersebut, penelitian ini menguji model yang terdiri atas "
    "enam konstruk, yaitu online trust, e-service quality, dan perceived "
    "security sebagai variabel eksogen; customer satisfaction dan brand image "
    "sebagai variabel mediasi; serta purchase intention sebagai variabel "
    "endogen. Model diuji dengan delapan hipotesis menggunakan data 200 "
    "responden dan dua perangkat analisis, yaitu AMOS dan SmartPLS. Penelitian "
    "ini diharapkan memberikan kontribusi teoretis berupa pengujian mediasi "
    "ganda kepuasan dan citra merek, kontribusi praktis berupa prioritas "
    "pengelolaan kepercayaan dan kepuasan konsumen, serta kontribusi "
    "metodologis berupa perbandingan hasil CB-SEM dan PLS-SEM pada dataset yang "
    "sama."
)

heading(2, "1.2 Rumusan Masalah")
body(
    "Berdasarkan latar belakang di atas, masalah penelitian dirumuskan sebagai "
    "berikut.", indent=True, after=6
)
numbered([
    "Bagaimana pengaruh online trust, e-service quality, dan perceived security "
    "terhadap customer satisfaction?",
    "Bagaimana pengaruh online trust dan customer satisfaction terhadap brand "
    "image?",
    "Bagaimana pengaruh customer satisfaction, brand image, dan perceived "
    "security terhadap purchase intention?",
    "Sejauh mana customer satisfaction dan brand image memediasi pengaruh online "
    "trust terhadap purchase intention?",
])

heading(2, "1.3 Tujuan Penelitian")
body(
    "Sejalan dengan rumusan masalah, penelitian ini bertujuan untuk:",
    after=6
)
numbered([
    "menganalisis pengaruh online trust, e-service quality, dan perceived "
    "security terhadap customer satisfaction;",
    "menganalisis pengaruh online trust dan customer satisfaction terhadap "
    "brand image;",
    "menganalisis pengaruh customer satisfaction, brand image, dan perceived "
    "security terhadap purchase intention; dan",
    "menganalisis peran mediasi customer satisfaction dan brand image dalam "
    "hubungan antara online trust dan purchase intention.",
])

heading(2, "1.4 Manfaat Penelitian")
body(
    "Secara teoretis, penelitian ini memperkaya literatur perilaku konsumen "
    "daring dengan menguji kepuasan dan citra merek sebagai mediasi ganda antara "
    "kepercayaan dan niat beli. Pengujian tersebut melengkapi studi terdahulu "
    "yang umumnya hanya menempatkan kepercayaan sebagai prediktor langsung "
    "(Hanaysha et al., 2025; Ruanguttamanun & Peemanee, 2022)."
)
body(
    "Secara praktis, hasil penelitian dapat menjadi dasar bagi pengelola platform "
    "e-commerce dalam menentukan prioritas investasi. Apabila kepercayaan dan "
    "kepuasan terbukti menjadi penggerak utama, maka program peningkatan "
    "transparansi informasi, konsistensi layanan, dan penanganan keluhan perlu "
    "ditempatkan sebagai prioritas dibandingkan perluasan fitur semata. "
    "Perbandingan hasil CB-SEM dan PLS-SEM juga memberikan manfaat metodologis "
    "bagi peneliti berikutnya dalam memilih pendekatan analisis yang sesuai "
    "dengan tujuan penelitian."
)

# ======================= BAB II =======================
heading(1, "BAB II\nTELAAH PUSTAKA DAN PENGEMBANGAN HIPOTESIS", page_break=True)

heading(2, "2.1 Landasan Teori")
heading(3, "2.1.1 Online Trust")
body(
    "Kepercayaan daring didefinisikan sebagai kesediaan konsumen untuk "
    "bergantung pada platform e-commerce berdasarkan keyakinan bahwa platform "
    "tersebut jujur, kompeten, dan dapat diandalkan dalam memenuhi kewajibannya "
    "(Qalati et al., 2021; Hanaysha et al., 2025). Kepercayaan terbentuk dari "
    "pengalaman langsung maupun tidak langsung, misalnya ulasan konsumen, "
    "reputasi platform, dan konsistensi layanan. Dalam konteks pertukaran yang "
    "tidak dapat diamati secara fisik, kepercayaan berfungsi sebagai mekanisme "
    "pengganti kontrol yang mengurangi persepsi risiko dan memungkinkan "
    "konsumen mengambil keputusan."
)
heading(3, "2.1.2 E-Service Quality")
body(
    "Kualitas layanan elektronik merupakan evaluasi konsumen terhadap keseluruhan "
    "proses layanan daring, mencakup kecepatan respons, akurasi, kemudahan "
    "penggunaan, keandalan sistem, dan dukungan purna jual (Rita et al., 2019; "
    "Purnamasari & Suryandari, 2023). Kepercayaan sering diposisikan sebagai "
    "jalur perantara antara kualitas layanan dan niat beli (Putra & Lestari, "
    "2023). Kualitas layanan yang tinggi mengurangi "
    "biaya usaha (effort) yang harus dikeluarkan konsumen dan meningkatkan "
    "kemungkinan pengalaman belanja yang memuaskan. Sebaliknya, kegagalan "
    "layanan seperti keterlambatan pengiriman atau sulitnya menghubungi layanan "
    "pelanggan dapat menurunkan kepuasan dan kepercayaan."
)
heading(3, "2.1.3 Perceived Security")
body(
    "Persepsi keamanan didefinisikan sebagai keyakinan konsumen bahwa data "
    "pribadi dan transaksi keuangannya terlindungi dari penyalahgunaan, "
    "penipuan, dan akses tidak sah (Melissa & Laulita, 2024). Persepsi ini "
    "terbentuk dari isyarat yang tersedia pada platform, seperti kebijakan "
    "privasi, prosedur verifikasi, dan jaminan keamanan pembayaran. Keamanan "
    "yang dipersepsikan tinggi menurunkan kekhawatiran konsumen sehingga "
    "konsumen lebih nyaman melanjutkan transaksi."
)
heading(3, "2.1.4 Customer Satisfaction")
body(
    "Kepuasan pelanggan merupakan evaluasi afektif konsumen atas pengalaman "
    "berbelanja yang dibandingkan dengan harapan sebelumnya (Rita et al., 2019; "
    "Sunyoto et al., 2024). Kepuasan muncul ketika kinerja yang dirasakan "
    "memenuhi atau melampaui harapan, dan sebaliknya menimbulkan "
    "ketidakpuasan ketika kinerja berada di bawah harapan. Dalam konteks "
    "e-commerce, kepuasan mencakup kepuasan terhadap produk yang diterima, "
    "proses transaksi, pelayanan, dan nilai yang diperoleh."
)
heading(3, "2.1.5 Brand Image")
body(
    "Citra merek merupakan kumpulan asosiasi, keyakinan, dan kesan yang "
    "terbentuk dalam ingatan konsumen mengenai suatu merek atau platform "
    "(Windyaswara & Cokki, 2024). Citra merek yang positif membantu konsumen "
    "menyederhanakan informasi, menurunkan risiko yang dipersepsikan, dan "
    "memberikan alasan emosional untuk memilih platform tertentu dibandingkan "
    "pesaing."
)
heading(3, "2.1.6 Purchase Intention")
body(
    "Niat beli merupakan kecenderungan atau kemungkinan konsumen untuk membeli "
    "produk atau jasa pada masa mendatang (Hanaysha et al., 2025). Niat beli "
    "dipandang sebagai prediktor terdekat perilaku pembelian karena "
    "mencerminkan keputusan konsumen setelah mempertimbangkan informasi, "
    "kepercayaan, dan evaluasi pengalaman. Indikatornya mencakup niat membeli, "
    "rencana membeli ulang, dan kesediaan merekomendasikan platform."
)

heading(2, "2.2 Pengembangan Hipotesis")
body(
    "Online trust menurunkan ketidakpastian dan meningkatkan keyakinan konsumen "
    "bahwa platform akan memenuhi janjinya. Keyakinan tersebut membuat "
    "pengalaman transaksi terasa lebih aman dan dapat diprediksi sehingga "
    "mendorong kepuasan (Qalati et al., 2021; Ruanguttamanun & Peemanee, 2022). "
    "Oleh karena itu, dirumuskan hipotesis pertama."
)
body("H1: Online trust berpengaruh positif signifikan terhadap customer "
     "satisfaction.", indent=False, italic=True)
body(
    "Kualitas layanan elektronik yang tinggi, seperti respons cepat, akurasi "
    "pesanan, dan dukungan purna jual yang baik, meningkatkan kesesuaian antara "
    "harapan dan kinerja yang dirasakan sehingga menimbulkan kepuasan (Rita et "
    "al., 2019; Purnamasari & Suryandari, 2023)."
)
body("H2: E-service quality berpengaruh positif signifikan terhadap customer "
     "satisfaction.", indent=False, italic=True)
body(
    "Persepsi keamanan memberikan rasa nyaman dan menurunkan kekhawatiran "
    "konsumen terhadap penyalahgunaan data maupun dana. Rasa aman tersebut "
    "merupakan bagian dari pengalaman transaksi yang memuaskan (Melissa & "
    "Laulita, 2024)."
)
body("H3: Perceived security berpengaruh positif signifikan terhadap customer "
     "satisfaction.", indent=False, italic=True)
body(
    "Kepercayaan yang tinggi terhadap platform cenderung ditransfer menjadi "
    "asosiasi positif mengenai reputasi dan kredibilitas platform, sehingga "
    "memperkuat citra merek (Windyaswara & Cokki, 2024)."
)
body("H4: Online trust berpengaruh positif signifikan terhadap brand image.",
     indent=False, italic=True)
body(
    "Pengalaman yang memuaskan secara berulang memperkuat kesan positif "
    "terhadap platform dan membentuk citra merek yang lebih baik (Iffan et al., "
    "2024)."
)
body("H5: Customer satisfaction berpengaruh positif signifikan terhadap brand "
     "image.", indent=False, italic=True)
body(
    "Konsumen yang puas memiliki kecenderungan lebih tinggi untuk membeli "
    "kembali dan merekomendasikan platform kepada orang lain (Sunyoto et al., "
    "2024)."
)
body("H6: Customer satisfaction berpengaruh positif signifikan terhadap "
     "purchase intention.", indent=False, italic=True)
body(
    "Citra merek yang positif meningkatkan keyakinan konsumen terhadap kualitas "
    "dan keandalan platform sehingga mendorong niat membeli (Windyaswara & "
    "Cokki, 2024; Hanaysha et al., 2025)."
)
body("H7: Brand image berpengaruh positif signifikan terhadap purchase "
     "intention.", indent=False, italic=True)
body(
    "Keamanan transaksi yang dipersepsikan tinggi menurunkan risiko yang "
    "dirasakan dan meningkatkan kesediaan konsumen untuk bertransaksi "
    "(Melissa & Laulita, 2024)."
)
body("H8: Perceived security berpengaruh positif signifikan terhadap purchase "
     "intention.", indent=False, italic=True)

heading(2, "2.3 Penelitian Terdahulu")
body(
    "Beberapa penelitian terdahulu yang relevan dengan model penelitian ini "
    "dirangkum pada Tabel 2.1. Secara umum, studi-studi tersebut menunjukkan "
    "bahwa kepercayaan, kualitas layanan, dan keamanan berperan dalam membentuk "
    "kepuasan, citra merek, dan niat beli, meskipun jalur dan kekuatan "
    "pengaruhnya berbeda-beda."
)
caption("Tabel 2.1 Penelitian Terdahulu")
table(
    ["No", "Peneliti (Tahun)", "Variabel", "Metode dan Sampel", "Temuan Utama"],
    [
        ["1", "Qalati et al. (2021)",
         "X: perceived service quality, website quality, reputation; M: trust, "
         "perceived risk; Y: purchase intention",
         "PLS-SEM; n = 356",
         "Trust memediasi pengaruh kualitas layanan dan reputasi terhadap niat "
         "beli; perceived risk berperan sebagai moderator."],
        ["2", "Ruanguttamanun dan Peemanee (2022)",
         "X: e-service quality, online trust; Y: purchase intention",
         "SEM; n = 385 (Lazada)",
         "E-service quality dan online trust berpengaruh positif terhadap niat "
         "beli."],
        ["3", "Purnamasari dan Suryandari (2023)",
         "X: e-service quality; M: e-satisfaction, e-trust; Y: e-repurchase "
         "intention",
         "SmartPLS 4; n = 264",
         "E-service quality berpengaruh positif; e-satisfaction dan e-trust "
         "memediasi pengaruhnya terhadap niat beli ulang."],
        ["4", "Iffan et al. (2024)",
         "X: e-service quality; M: trust, satisfaction; Y: repurchase intention",
         "SEM-PLS",
         "E-service quality tidak berpengaruh langsung terhadap niat beli ulang, "
         "tetapi bekerja melalui trust dan satisfaction."],
        ["5", "Sunyoto et al. (2024)",
         "X: e-service quality; M: e-satisfaction, e-trust; Y: purchase "
         "intention",
         "Kuantitatif; n = 150",
         "E-satisfaction dan e-trust memediasi pengaruh e-service quality "
         "terhadap niat beli."],
        ["6", "Windyaswara dan Cokki (2024)",
         "X: brand image, e-service quality, trust; Y: purchase intention",
         "PLS-SEM; n = 350",
         "Citra merek, kualitas layanan elektronik, dan kepercayaan berpengaruh "
         "terhadap niat beli."],
        ["7", "Melissa dan Laulita (2024)",
         "X: information, system, dan service quality; M: trust; Y: purchase "
         "intention",
         "PLS-SEM (SmartPLS 3.9); n = 280",
         "Kualitas platform berpengaruh terhadap trust dan niat beli pada "
         "cross-border e-commerce."],
        ["8", "Hanaysha et al. (2025)",
         "X: customer reviews, website quality, perceived service quality, "
         "product assortment; M: trust; Y: online purchase intention",
         "PLS-SEM",
         "Trust memediasi pengaruh isyarat platform terhadap niat beli daring."],
        ["9", "Melani dan Hamid (2023)",
         "X: online trust, risk perception, delivery risk; Y: online purchase "
         "intention",
         "Regresi linear berganda; n = 120",
         "Online trust dan delivery risk tidak berpengaruh signifikan terhadap "
         "niat beli, sedangkan risk perception berpengaruh signifikan."],
        ["10", "Putra dan Lestari (2023)",
         "X: perceived service quality; M: trust; moderator: perceived risk; "
         "Y: purchase intention",
         "Regresi berganda, MRA, dan uji Sobel",
         "Kualitas layanan dan trust berpengaruh signifikan terhadap niat "
         "beli; perceived risk tidak terbukti memoderasi."],
    ],
    widths=[1.0, 2.7, 4.0, 2.9, 3.4],
)
source_note("Sumber: Diolah dari berbagai penelitian terdahulu (2021–2025)")

heading(2, "2.4 Kerangka Pemikiran")
body(
    "Berdasarkan landasan teori dan penelitian terdahulu, kerangka pemikiran "
    "penelitian ini menempatkan online trust, e-service quality, dan perceived "
    "security sebagai variabel eksogen. Ketiga variabel tersebut memengaruhi "
    "customer satisfaction dan brand image sebagai variabel mediasi, yang "
    "selanjutnya memengaruhi purchase intention sebagai variabel endogen. "
    "Hubungan antarvariabel tersebut digambarkan pada Gambar 2.1."
)
figure(FIG_MODEL, "Gambar 2.1 Kerangka Pemikiran Penelitian", width_cm=14.0)
body(
    "Gambar 2.1 menunjukkan delapan jalur yang diuji. Tiga jalur pertama "
    "menghubungkan variabel eksogen dengan customer satisfaction (H1–H3), dua "
    "jalur berikutnya menghubungkan online trust dan customer satisfaction "
    "dengan brand image (H4–H5), dua jalur menghubungkan customer satisfaction "
    "dan brand image dengan purchase intention (H6–H7), dan satu jalur "
    "menghubungkan perceived security secara langsung dengan purchase intention "
    "(H8)."
)

# ======================= BAB III =======================
heading(1, "BAB III\nMETODE PENELITIAN", page_break=True)

heading(2, "3.1 Desain Penelitian")
body(
    "Penelitian ini menggunakan pendekatan kuantitatif dengan jenis explanatory "
    "research, yaitu penelitian yang bertujuan menjelaskan hubungan kausal "
    "antarvariabel melalui pengujian hipotesis. Data dikumpulkan dalam satu "
    "waktu tertentu (cross-sectional) dan dianalisis menggunakan structural "
    "equation modeling (SEM). Pendekatan ini dipilih karena model penelitian "
    "melibatkan konstruk laten yang diukur melalui beberapa indikator serta "
    "hubungan mediasi yang tidak dapat diuji secara memadai dengan regresi "
    "biasa."
)

heading(2, "3.2 Populasi dan Sampel")
body(
    "Populasi penelitian adalah konsumen yang pernah berbelanja melalui platform "
    "e-commerce di Indonesia. Sampel dipilih dengan teknik purposive sampling "
    "berdasarkan kriteria pernah melakukan transaksi dalam dua belas bulan "
    "terakhir dan berusia minimal 17 tahun. Jumlah sampel yang dianalisis adalah "
    "200 responden. Jumlah tersebut memenuhi pedoman kecukupan sampel untuk SEM, "
    "yaitu minimal lima sampai sepuluh kali jumlah indikator (Hair et al., 2019)."
)
body(
    "Perlu ditegaskan bahwa dataset yang digunakan dalam mini paper ini "
    "merupakan data simulasi yang dibangkitkan secara komputasional, bukan hasil "
    "survei lapangan. Data simulasi digunakan untuk melatih prosedur analisis "
    "CB-SEM dan PLS-SEM, sehingga seluruh angka yang dilaporkan berfungsi "
    "sebagai ilustrasi prosedur dan tidak dimaksudkan sebagai generalisasi "
    "empiris."
)

heading(2, "3.3 Definisi Operasional dan Pengukuran")
body(
    "Penelitian ini menggunakan enam konstruk reflektif yang masing-masing "
    "diukur dengan lima indikator. Definisi operasional dan jumlah item "
    "disajikan pada Tabel 3.1, sedangkan pernyataan lengkap setiap indikator "
    "disajikan pada Lampiran 1."
)
caption("Tabel 3.1 Definisi Operasional Variabel")
table(
    ["Konstruk", "Definisi Operasional", "Indikator", "Item", "Skala"],
    [
        ["Online Trust (OTR)",
         "Keyakinan konsumen bahwa platform jujur, kompeten, dan dapat "
         "diandalkan",
         "otr1–otr5", "5", "Likert 1–10"],
        ["E-Service Quality (ESDQ)",
         "Evaluasi konsumen terhadap kecepatan, akurasi, kemudahan, dan dukungan "
         "layanan daring",
         "esdq1–esdq5", "5", "Likert 1–10"],
        ["Perceived Security (PSR)",
         "Persepsi konsumen bahwa data pribadi dan transaksi terlindungi dari "
         "penyalahgunaan",
         "psr1–psr5", "5", "Likert 1–10"],
        ["Customer Satisfaction (CSAT)",
         "Evaluasi afektif konsumen atas pengalaman berbelanja dibandingkan "
         "harapan",
         "csat1–csat5", "5", "Likert 1–10"],
        ["Brand Image (BIMG)",
         "Asosiasi dan reputasi platform yang terbentuk dalam ingatan konsumen",
         "bimg1–bimg5", "5", "Likert 1–10"],
        ["Purchase Intention (PINT)",
         "Kecenderungan konsumen untuk membeli, membeli ulang, dan "
         "merekomendasikan platform",
         "pint1–pint5", "5", "Likert 1–10"],
    ],
    widths=[3.3, 6.3, 2.2, 1.2, 1.8],
)
source_note()

heading(2, "3.4 Instrumen Penelitian")
body(
    "Instrumen penelitian berbentuk kuesioner dengan skala Likert sepuluh poin "
    "yang berkisar dari 1 (sangat tidak setuju) sampai 10 (sangat setuju). "
    "Penggunaan sepuluh poin dipilih untuk memperoleh variasi jawaban yang lebih "
    "halus dibandingkan skala lima poin. Kuesioner terdiri atas dua bagian, "
    "yaitu data demografi responden dan 30 pernyataan yang mewakili enam "
    "konstruk penelitian."
)

heading(2, "3.5 Teknik Analisis Data")
body(
    "Analisis dilakukan dengan dua pendekatan SEM yang saling melengkapi, yaitu "
    "CB-SEM menggunakan AMOS dan PLS-SEM menggunakan SmartPLS. Kedua pendekatan "
    "digunakan untuk memeriksa konsistensi arah dan signifikansi hubungan "
    "antarvariabel."
)
heading(3, "3.5.1 CB-SEM dengan AMOS")
body(
    "Analisis CB-SEM mengikuti prosedur dua tahap (Anderson & Gerbing, 1988), "
    "yaitu evaluasi model pengukuran kemudian evaluasi model struktural. "
    "Estimasi dilakukan dengan metode maximum likelihood. Kriteria kecocokan "
    "model mengacu pada Hu dan Bentler (1999), yaitu CMIN/DF ≤ 2, CFI dan TLI "
    "≥ 0,95, RMSEA ≤ 0,08, serta GFI dan AGFI ≥ 0,90 (nilai ≥ 0,85 masih "
    "diterima sebagai marginal fit). Signifikansi jalur dinilai dari critical "
    "ratio (C.R.) > 1,96 atau p < 0,05."
)
heading(3, "3.5.2 PLS-SEM dengan SmartPLS")
body(
    "Evaluasi PLS-SEM dilakukan melalui dua tahap. Pertama, evaluasi model "
    "pengukuran mencakup outer loading ≥ 0,70, average variance extracted (AVE) "
    "≥ 0,50, composite reliability (CR) ≥ 0,70, serta validitas diskriminan "
    "melalui HTMT < 0,85 dan kriteria Fornell-Larcker (Fornell & Larcker, 1981; "
    "Henseler et al., 2015; Hair et al., 2019). Kedua, evaluasi model "
    "struktural mencakup koefisien determinasi (R²), relevansi prediktif (Q²), "
    "SRMR, dan pengujian hipotesis dengan bootstrapping 5.000 subsampel "
    "(Shmueli et al., 2019; Sarstedt et al., 2021)."
)
caption("Tabel 3.2 Kriteria Evaluasi Model")
table(
    ["Indeks", "Kriteria", "Sumber"],
    [
        ["CMIN/DF", "≤ 2,0", "Hu dan Bentler (1999)"],
        ["CFI, TLI", "≥ 0,95", "Hu dan Bentler (1999)"],
        ["RMSEA", "≤ 0,08", "Hu dan Bentler (1999)"],
        ["GFI, AGFI", "≥ 0,90 (≥ 0,85 marginal)", "Hu dan Bentler (1999)"],
        ["SRMR", "< 0,08", "Hu dan Bentler (1999)"],
        ["Outer loading", "≥ 0,70", "Hair et al. (2019)"],
        ["AVE", "≥ 0,50", "Fornell dan Larcker (1981)"],
        ["Composite reliability", "≥ 0,70", "Hair et al. (2019)"],
        ["HTMT", "< 0,85", "Henseler et al. (2015)"],
    ],
    widths=[4.2, 4.6, 6.0],
)
source_note("Sumber: Diolah dari berbagai sumber (2026)")

# ======================= BAB IV =======================
heading(1, "BAB IV\nHASIL DAN PEMBAHASAN", page_break=True)

heading(2, "4.1 Karakteristik Responden")
body(
    "Responden penelitian (data simulasi) berjumlah 200 orang dengan karakteristik demografi "
    "yang beragam. Sebagian besar responden berjenis kelamin perempuan (58,0%), "
    "berusia 21–23 tahun (44,0%), dan berpendidikan terakhir SMA/SMK (62,5%). "
    "Platform yang paling banyak digunakan adalah Shopee (34,0%), diikuti "
    "Tokopedia (23,0%) dan Lazada (17,0%). Sebagian besar responden berbelanja "
    "3–5 kali per bulan (37,0%) dengan nilai transaksi Rp100.000–Rp300.000 "
    "(38,5%). Rincian karakteristik responden disajikan pada Tabel 4.1."
)
caption("Tabel 4.1 Karakteristik Responden")
table(
    ["Karakteristik", "Kategori", "f", "%"],
    [
        ["Jenis kelamin", "Laki-laki", "84", "42,0"],
        ["", "Perempuan", "116", "58,0"],
        ["Usia", "17–20 tahun", "28", "14,0"],
        ["", "21–23 tahun", "88", "44,0"],
        ["", "24–26 tahun", "56", "28,0"],
        ["", "> 26 tahun", "28", "14,0"],
        ["Pendidikan", "SMA/SMK", "125", "62,5"],
        ["", "D3/S1", "57", "28,5"],
        ["", "S2/S3", "18", "9,0"],
        ["Pendapatan", "< Rp1.000.000", "51", "25,5"],
        ["", "Rp1.000.000–Rp2.500.000", "69", "34,5"],
        ["", "Rp2.500.001–Rp5.000.000", "53", "26,5"],
        ["", "> Rp5.000.000", "27", "13,5"],
        ["Platform", "Shopee", "68", "34,0"],
        ["", "Tokopedia", "46", "23,0"],
        ["", "Lazada", "34", "17,0"],
        ["", "TikTok Shop", "27", "13,5"],
        ["", "Blibli", "15", "7,5"],
        ["", "Lainnya", "10", "5,0"],
        ["Frekuensi belanja", "1–2 kali/bulan", "31", "15,5"],
        ["", "3–5 kali/bulan", "74", "37,0"],
        ["", "6–10 kali/bulan", "70", "35,0"],
        ["", "> 10 kali/bulan", "25", "12,5"],
        ["Nilai transaksi", "< Rp100.000", "54", "27,0"],
        ["", "Rp100.000–Rp300.000", "77", "38,5"],
        ["", "Rp300.001–Rp500.000", "46", "23,0"],
        ["", "> Rp500.000", "23", "11,5"],
    ],
    widths=[3.6, 5.6, 1.6, 1.8],
    center_cols={2, 3},
)
source_note()

heading(2, "4.2 Evaluasi Model Pengukuran")
body(
    "Evaluasi model pengukuran menunjukkan bahwa seluruh indikator memenuhi "
    "kriteria validitas konvergen. Nilai outer loading berada pada rentang "
    "0,790–0,899 sehingga seluruh indikator dinyatakan valid dan tidak ada item "
    "yang perlu dieliminasi. Nilai variance inflation factor (VIF) seluruh "
    "indikator berada di bawah 5,000 (2,190–3,688), sehingga tidak terdapat "
    "masalah multikolinearitas antarikator dalam satu konstruk."
)
body(
    "Reliabilitas konstruk juga terpenuhi. Cronbach’s alpha berada pada rentang "
    "0,892–0,926, rho_A 0,908–0,970, dan composite reliability 0,918–0,944, "
    "seluruhnya di atas ambang 0,70. Nilai AVE berkisar 0,693–0,771 sehingga "
    "setiap konstruk menjelaskan lebih dari 50% varians indikatornya. Rincian "
    "nilai reliabilitas dan AVE disajikan pada Tabel 4.2."
)
caption("Tabel 4.2 Reliabilitas Konstruk dan Validitas Konvergen")
table(
    ["Konstruk", "Cronbach’s α", "rho_A", "CR", "AVE", "Keterangan"],
    [
        ["OTR", "0,918", "0,923", "0,939", "0,754", "Reliabel dan valid"],
        ["ESDQ", "0,892", "0,970", "0,918", "0,693", "Reliabel dan valid"],
        ["PSR", "0,913", "0,917", "0,935", "0,743", "Reliabel dan valid"],
        ["CSAT", "0,926", "0,927", "0,944", "0,771", "Reliabel dan valid"],
        ["BIMG", "0,908", "0,908", "0,931", "0,731", "Reliabel dan valid"],
        ["PINT", "0,923", "0,926", "0,942", "0,765", "Reliabel dan valid"],
    ],
    widths=[2.6, 3.0, 2.0, 2.0, 2.0, 3.4],
    center_cols={1, 2, 3, 4},
)
source_note()

body(
    "Validitas diskriminan diuji dengan dua pendekatan. Pertama, nilai HTMT "
    "tertinggi adalah 0,599 pada pasangan BIMG–PINT, jauh di bawah ambang 0,85, "
    "sehingga setiap konstruk terbukti mengukur dimensi yang berbeda (Tabel "
    "4.3). Kedua, kriteria Fornell-Larcker terpenuhi karena akar AVE setiap "
    "konstruk pada diagonal (0,832–0,878) lebih besar daripada korelasi dengan "
    "konstruk lain (maksimum 0,550), sebagaimana ditunjukkan pada Tabel 4.4."
)
caption("Tabel 4.3 Validitas Diskriminan — HTMT")
table(
    ["Konstruk", "OTR", "ESDQ", "PSR", "CSAT", "BIMG", "PINT"],
    [
        ["OTR", "—", "0,374", "0,299", "0,460", "0,420", "0,442"],
        ["ESDQ", "0,374", "—", "0,173", "0,120", "0,176", "0,111"],
        ["PSR", "0,299", "0,173", "—", "0,341", "0,245", "0,211"],
        ["CSAT", "0,460", "0,120", "0,341", "—", "0,556", "0,567"],
        ["BIMG", "0,420", "0,176", "0,245", "0,556", "—", "0,599"],
        ["PINT", "0,442", "0,111", "0,211", "0,567", "0,599", "—"],
    ],
    widths=[2.8, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9],
    center_cols={1, 2, 3, 4, 5, 6},
)
source_note()

caption("Tabel 4.4 Validitas Diskriminan — Fornell-Larcker")
table(
    ["Konstruk", "OTR", "ESDQ", "PSR", "CSAT", "BIMG", "PINT"],
    [
        ["OTR", "0,868", "0,343", "0,272", "0,428", "0,387", "0,410"],
        ["ESDQ", "0,343", "0,832", "0,146", "0,117", "0,171", "0,103"],
        ["PSR", "0,272", "0,146", "0,862", "0,316", "0,223", "0,197"],
        ["CSAT", "0,428", "0,117", "0,316", "0,878", "0,512", "0,527"],
        ["BIMG", "0,387", "0,171", "0,223", "0,512", "0,855", "0,550"],
        ["PINT", "0,410", "0,103", "0,197", "0,527", "0,550", "0,875"],
    ],
    widths=[2.8, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9],
    center_cols={1, 2, 3, 4, 5, 6},
)
source_note()

heading(2, "4.3 Evaluasi Model Struktural")
body(
    "Model struktural CB-SEM menunjukkan tingkat kecocokan yang baik. Nilai "
    "CMIN/DF sebesar 1,202 berada di bawah 2,0; CFI 0,981 dan TLI 0,979 berada "
    "di atas 0,95; serta RMSEA 0,032 dengan PCLOSE 0,999 berada di bawah 0,08. "
    "Nilai GFI 0,872 dan AGFI 0,850 tergolong marginal fit, sedangkan "
    "p-value chi-square sebesar 0,004 signifikan, yang lazim terjadi pada sampel "
    "berukuran besar. Pada PLS-SEM, SRMR sebesar 0,045 dan NFI 0,909 juga "
    "menunjukkan model yang fit. Rincian indeks kecocokan disajikan pada Tabel "
    "4.5."
)
caption("Tabel 4.5 Indeks Kecocokan Model")
table(
    ["Indeks", "Nilai", "Kriteria", "Keterangan"],
    [
        ["CMIN/DF", "1,202", "≤ 2,0", "Good fit"],
        ["CFI", "0,981", "≥ 0,95", "Good fit"],
        ["TLI", "0,979", "≥ 0,95", "Good fit"],
        ["RMSEA", "0,032", "≤ 0,08", "Good fit (PCLOSE 0,999)"],
        ["GFI", "0,872", "≥ 0,90", "Marginal fit"],
        ["AGFI", "0,850", "≥ 0,85", "Marginal fit"],
        ["p (chi-square)", "0,004", "> 0,05", "Signifikan (sensitif N)"],
        ["SRMR (PLS)", "0,045", "< 0,08", "Model fit"],
        ["NFI (PLS)", "0,909", "Mendekati 1", "Model fit"],
    ],
    widths=[3.6, 2.4, 3.2, 5.6],
    center_cols={1, 2},
)
source_note()

body(
    "Nilai R² menunjukkan bahwa model mampu menjelaskan 22,8% variasi customer "
    "satisfaction, 29,7% variasi brand image, dan 38,4% variasi purchase "
    "intention. Nilai Q² seluruh konstruk endogen lebih besar dari nol "
    "(0,092–0,373) sehingga model memiliki relevansi prediktif. Rincian nilai "
    "R² dan Q² disajikan pada Tabel 4.6."
)
caption("Tabel 4.6 Koefisien Determinasi dan Relevansi Prediktif")
table(
    ["Konstruk Endogen", "R²", "Q²", "Keterangan"],
    [
        ["Customer Satisfaction (CSAT)", "0,228", "0,373", "Prediktif kuat"],
        ["Brand Image (BIMG)", "0,297", "0,185", "Prediktif moderat"],
        ["Purchase Intention (PINT)", "0,384", "0,092", "Prediktif kecil"],
    ],
    widths=[5.6, 2.2, 2.2, 4.6],
    center_cols={1, 2},
)
source_note()

body(
    "Pengujian hipotesis dilakukan dengan dua pendekatan. Pada CB-SEM, "
    "signifikansi dinilai dari nilai C.R.; pada PLS-SEM, signifikansi dinilai "
    "dari t-statistic hasil bootstrapping 5.000 subsampel. Hasil pengujian "
    "menunjukkan bahwa enam hipotesis diterima (H1, H3, H4, H5, H6, dan H7) dan "
    "dua hipotesis ditolak (H2 dan H8). Arah dan signifikansi kedua pendekatan "
    "konsisten, sebagaimana disajikan pada Tabel 4.7."
)
caption("Tabel 4.7 Hasil Uji Hipotesis")
table(
    ["Hipotesis", "Jalur", "CB-SEM β (C.R.)", "PLS-SEM β (t)", "Keputusan"],
    [
        ["H1", "OTR → CSAT", "0,457 (5,322)***", "0,385 (6,047)***", "Diterima"],
        ["H2", "ESDQ → CSAT", "-0,098 (-1,019)", "-0,047 (0,702)", "Ditolak"],
        ["H3", "PSR → CSAT", "0,221 (2,968)**", "0,218 (3,348)**", "Diterima"],
        ["H4", "OTR → BIMG", "0,210 (2,746)**", "0,206 (3,222)**", "Diterima"],
        ["H5", "CSAT → BIMG", "0,432 (5,623)***", "0,424 (7,064)***", "Diterima"],
        ["H6", "CSAT → PINT", "0,354 (4,270)***", "0,329 (5,049)***", "Diterima"],
        ["H7", "BIMG → PINT", "0,440 (5,058)***", "0,380 (6,722)***", "Diterima"],
        ["H8", "PSR → PINT", "0,005 (0,075)", "0,008 (0,135)", "Ditolak"],
    ],
    widths=[2.0, 3.0, 3.6, 3.4, 2.6],
    center_cols={0, 2, 3, 4},
)
source_note("Sumber: Hasil pengolahan data (2026). *** p < 0,001; ** p < 0,01")

body(
    "Tabel 4.8 merangkum pengaruh langsung, tidak langsung, dan total. Pengaruh "
    "online trust terhadap purchase intention seluruhnya bersifat tidak langsung "
    "(0,267), yaitu melalui customer satisfaction dan brand image. Perceived "
    "security hampir tidak memiliki pengaruh langsung terhadap purchase "
    "intention (0,008), tetapi pengaruh tidak langsungnya melalui customer "
    "satisfaction cukup berarti (0,107)."
)
caption("Tabel 4.8 Pengaruh Langsung, Tidak Langsung, dan Total")
table(
    ["Jalur", "Langsung", "Tidak Langsung", "Total"],
    [
        ["OTR → PINT", "—", "0,267", "0,267"],
        ["PSR → PINT", "0,008", "0,107", "0,115"],
        ["CSAT → PINT", "0,329", "0,161", "0,490"],
        ["OTR → BIMG", "0,206", "0,163", "0,369"],
        ["OTR → CSAT", "0,385", "—", "0,385"],
    ],
    widths=[5.0, 3.0, 3.6, 3.0],
    center_cols={1, 2, 3},
)
source_note()

body(
    "Tangkapan layar keluaran AMOS dan diagram jalur hasil estimasi PLS-SEM "
    "disajikan pada Lampiran 4 dan Lampiran 5."
)

heading(2, "4.4 Pembahasan")
body(
    "H1 diterima. Online trust berpengaruh positif signifikan terhadap customer "
    "satisfaction (β = 0,385; p < 0,001). Temuan ini sejalan dengan Qalati et "
    "al. (2021) serta Ruanguttamanun dan Peemanee (2022) yang menyatakan bahwa "
    "kepercayaan menurunkan ketidakpastian sehingga pengalaman transaksi terasa "
    "lebih aman dan memuaskan. Kepercayaan menjadi jalur terkuat dalam "
    "pembentukan kepuasan pada model ini."
)
body(
    "H2 ditolak. E-service quality tidak berpengaruh signifikan terhadap "
    "customer satisfaction (β = -0,047; p = 0,482). Temuan ini berbeda dari "
    "Rita et al. (2019) serta Purnamasari dan Suryandari (2023) yang menemukan "
    "pengaruh positif. Salah satu penjelasannya adalah korelasi yang cukup tinggi "
    "antara e-service quality dan online trust (r = 0,343), sehingga varians "
    "unik e-service quality relatif kecil setelah online trust masuk ke dalam "
    "model. Dengan kata lain, konsumen menilai kualitas layanan terutama melalui "
    "kepercayaan yang telah terbentuk, bukan sebagai penentu kepuasan yang "
    "berdiri sendiri. Pandangan ini sejalan dengan Putra dan Lestari (2023) yang "
    "menempatkan trust sebagai jalur perantara pengaruh kualitas layanan "
    "terhadap niat beli."
)
body(
    "H3 diterima. Perceived security berpengaruh positif signifikan terhadap "
    "customer satisfaction (β = 0,218; p = 0,001). Rasa aman terhadap "
    "perlindungan data dan transaksi meningkatkan kenyamanan konsumen sehingga "
    "pengalaman belanja dinilai lebih memuaskan. Temuan ini memperkuat argumen "
    "Melissa dan Laulita (2024) mengenai pentingnya keamanan sebagai bagian dari "
    "kualitas platform."
)
body(
    "H4 diterima. Online trust berpengaruh positif signifikan terhadap brand "
    "image (β = 0,206; p = 0,001). Kepercayaan yang terbentuk dari pengalaman "
    "dan reputasi ditransfer menjadi asosiasi positif mengenai kredibilitas "
    "platform, sejalan dengan temuan Windyaswara dan Cokki (2024)."
)
body(
    "H5 diterima. Customer satisfaction berpengaruh positif signifikan terhadap "
    "brand image (β = 0,424; p < 0,001). Jalur ini merupakan koefisien jalur "
    "terbesar pada model PLS-SEM. Pengalaman yang memuaskan secara berulang memperkuat "
    "kesan positif konsumen terhadap platform sehingga citra merek meningkat. "
    "Temuan ini mendukung pandangan bahwa citra merek tidak hanya dibentuk oleh "
    "komunikasi pemasaran, tetapi juga oleh pengalaman konsumen yang nyata."
)
body(
    "H6 diterima. Customer satisfaction berpengaruh positif signifikan terhadap "
    "purchase intention (β = 0,329; p < 0,001). Konsumen yang puas memiliki "
    "kecenderungan lebih tinggi untuk membeli kembali dan merekomendasikan "
    "platform, sebagaimana ditemukan Sunyoto et al. (2024)."
)
body(
    "H7 diterima. Brand image berpengaruh positif signifikan terhadap purchase "
    "intention (β = 0,380; p < 0,001) dan merupakan pengaruh langsung terbesar "
    "terhadap purchase intention. Citra merek yang positif menurunkan risiko "
    "yang dipersepsikan dan meningkatkan keyakinan konsumen terhadap kualitas "
    "platform, sejalan dengan Windyaswara dan Cokki (2024) serta Hanaysha et al. "
    "(2025)."
)
body(
    "H8 ditolak. Perceived security tidak berpengaruh langsung terhadap purchase "
    "intention (β = 0,008; p = 0,893). Pengaruh perceived security sepenuhnya "
    "berjalan melalui customer satisfaction dengan efek tidak langsung sebesar "
    "0,107. Temuan ini menunjukkan bahwa keamanan bukan insentif langsung untuk "
    "membeli, melainkan faktor yang membentuk kenyamanan dan kepuasan terlebih "
    "dahulu sebelum mendorong niat beli."
)
body(
    "Secara keseluruhan, hasil penelitian menunjukkan bahwa online trust "
    "merupakan anteseden paling konsisten dalam membentuk customer satisfaction "
    "dan brand image, yang selanjutnya mendorong purchase intention. Peran "
    "mediasi ganda customer satisfaction dan brand image terbukti penting karena "
    "pengaruh online trust terhadap purchase intention seluruhnya bersifat tidak "
    "langsung. Temuan ini sejalan dengan Melani dan Hamid (2023) yang tidak "
    "menemukan pengaruh langsung online trust terhadap niat beli, serta dengan "
    "Putra dan Lestari (2023) yang menempatkan kepercayaan sebagai mediator "
    "dalam hubungan antara kualitas layanan dan niat beli."
)

heading(2, "4.5 Perbandingan Hasil CB-SEM dan PLS-SEM")
body(
    "Hasil CB-SEM dan PLS-SEM menunjukkan arah dan signifikansi yang konsisten "
    "untuk seluruh hipotesis. Perbedaan hanya terjadi pada besaran koefisien, "
    "misalnya H1 (0,457 pada CB-SEM dan 0,385 pada PLS-SEM) dan H7 (0,440 pada "
    "CB-SEM dan 0,380 pada PLS-SEM). Perbedaan ini wajar karena CB-SEM dengan "
    "maximum likelihood mengestimasi parameter dengan meminimalkan perbedaan "
    "matriks kovarians, sedangkan PLS-SEM memaksimalkan varians yang dijelaskan "
    "untuk tujuan prediksi (Hair et al., 2019)."
)
body(
    "Konsistensi hasil tersebut memperkuat keyakinan terhadap kesimpulan "
    "penelitian. CB-SEM lebih sesuai untuk menguji kecocokan model teoretis "
    "secara keseluruhan, sedangkan PLS-SEM lebih sesuai untuk mengevaluasi "
    "kemampuan prediktif dan menangani model yang kompleks (Shmueli et al., "
    "2019). Penggunaan keduanya secara bersamaan memberikan gambaran yang lebih "
    "lengkap dibandingkan hanya menggunakan satu pendekatan."
)

heading(2, "4.6 Implikasi Teoretis dan Praktis")
body(
    "Secara teoretis, penelitian ini memperkuat pandangan bahwa kepercayaan "
    "bekerja melalui mekanisme evaluatif, yaitu kepuasan dan citra merek, "
    "sebelum berubah menjadi niat beli. Model mediasi ganda ini memperluas "
    "studi terdahulu yang umumnya hanya menguji satu mediator (Iffan et al., "
    "2024; Sunyoto et al., 2024)."
)
body(
    "Secara praktis, pengelola platform e-commerce perlu memprioritaskan "
    "pembentukan kepercayaan, misalnya melalui transparansi informasi produk, "
    "konsistensi pemenuhan janji layanan, dan penanganan keluhan yang cepat. "
    "Kepercayaan yang tinggi akan meningkatkan kepuasan dan citra merek, yang "
    "pada akhirnya mendorong niat beli. Investasi pada keamanan transaksi juga "
    "tetap relevan, tetapi pengaruhnya terhadap niat beli bersifat tidak "
    "langsung sehingga perlu disertai upaya meningkatkan kepuasan konsumen."
)

# ======================= BAB V =======================
heading(1, "BAB V\nPENUTUP", page_break=True)

heading(2, "5.1 Kesimpulan")
body(
    "Penelitian ini menguji pengaruh online trust, e-service quality, dan "
    "perceived security terhadap purchase intention melalui customer "
    "satisfaction dan brand image. Berdasarkan analisis data simulasi dari 200 responden "
    "menggunakan CB-SEM dan PLS-SEM, dapat disimpulkan bahwa enam dari delapan "
    "hipotesis diterima. Online trust berpengaruh positif signifikan terhadap "
    "customer satisfaction dan brand image; customer satisfaction berpengaruh "
    "positif signifikan terhadap brand image dan purchase intention; serta brand "
    "image berpengaruh positif signifikan terhadap purchase intention."
)
body(
    "E-service quality tidak berpengaruh signifikan terhadap customer "
    "satisfaction, dan perceived security tidak berpengaruh langsung terhadap "
    "purchase intention. Pengaruh perceived security sepenuhnya dimediasi oleh "
    "customer satisfaction. Model penelitian mampu menjelaskan 38,4% variasi "
    "purchase intention dan memiliki relevansi prediktif yang memadai. Hasil "
    "CB-SEM dan PLS-SEM konsisten dalam hal arah dan signifikansi hubungan, "
    "sehingga kesimpulan penelitian ini relatif robust."
)

heading(2, "5.2 Keterbatasan Penelitian")
body(
    "Penelitian ini memiliki beberapa keterbatasan. Pertama, dataset yang "
    "digunakan merupakan data simulasi, bukan hasil survei lapangan, sehingga "
    "temuan tidak dapat digeneralisasi sebagai bukti empiris. Kedua, desain "
    "penelitian bersifat cross-sectional sehingga tidak dapat menangkap dinamika "
    "hubungan antarvariabel dalam jangka panjang. Ketiga, seluruh variabel diukur "
    "dari perspektif konsumen (single source), sehingga berpotensi menimbulkan "
    "common method bias. Keempat, nilai R² purchase intention sebesar 0,384 "
    "tergolong moderat, yang berarti masih terdapat variabel lain di luar model "
    "yang perlu dipertimbangkan."
)

heading(2, "5.3 Saran")
body(
    "Penelitian selanjutnya disarankan menggunakan data survei lapangan dengan "
    "prosedur pengambilan sampel yang lebih ketat agar temuan dapat "
    "digeneralisasi. Desain longitudinal dapat digunakan untuk melihat "
    "perubahan kepercayaan, kepuasan, dan niat beli sepanjang waktu. Penambahan "
    "variabel seperti pengalaman konsumen, jenis produk, dan kepercayaan pada "
    "penjual (seller trust) juga dapat memperkaya model. Selain itu, analisis "
    "multi-group berdasarkan jenis platform dan kelompok usia dapat memberikan "
    "wawasan yang lebih spesifik bagi pengelola e-commerce."
)

# ======================= DAFTAR PUSTAKA =======================
heading(1, "DAFTAR PUSTAKA", page_break=True)

REFS = [
    "Anderson, J. C., & Gerbing, D. W. (1988). Structural equation modeling in "
    "practice: A review and recommended two-step approach. Psychological "
    "Bulletin, 103(3), 411–423. https://doi.org/10.1037/0033-2909.103.3.411",

    "Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models "
    "with unobservable variables and measurement error. Journal of Marketing "
    "Research, 18(1), 39–50. https://doi.org/10.1177/002224378101800104",

    "Hair, J. F., Risher, J. J., Sarstedt, M., & Ringle, C. M. (2019). When to "
    "use and how to report the results of PLS-SEM. European Business Review, "
    "31(1), 2–24. https://doi.org/10.1108/EBR-11-2018-0203",

    "Hanaysha, J. R., Ramadan, H. I., & Alhyasat, K. M. K. (2025). Exploring the "
    "impact of customer reviews, website quality, perceived service quality, and "
    "product assortment on online purchase intention: The mediating role of "
    "trust. Telematics and Informatics Reports, 19, 100236. "
    "https://doi.org/10.1016/j.teler.2025.100236",

    "Henseler, J., Ringle, C. M., & Sarstedt, M. (2015). A new criterion for "
    "assessing discriminant validity in variance-based structural equation "
    "modeling. Journal of the Academy of Marketing Science, 43(1), 115–135. "
    "https://doi.org/10.1007/s11747-014-0403-8",

    "Hu, L., & Bentler, P. M. (1999). Cutoff criteria for fit indexes in "
    "covariance structure analysis: Conventional criteria versus new "
    "alternatives. Structural Equation Modeling, 6(1), 1–55. "
    "https://doi.org/10.1080/10705519909540118",

    "Iffan, M., Syafei, M. Y., & Cuong, N. D. (2024). The mediating roles of "
    "customer trust and satisfaction in e-service quality and the repurchase "
    "intention relationship. Australasian Accounting, Business and Finance "
    "Journal, 18(5), 107–129. https://doi.org/10.14453/aabfj.v18i5.07",

    "Melani, A., & Hamid, R. S. (2023). Peran online trust, risk perception, "
    "delivery risk dalam menentukan online purchase intention pada iGeneration "
    "yang menggunakan e-commerce. Jesya (Jurnal Ekonomi & Ekonomi Syariah), "
    "6(1), 395–407. https://doi.org/10.36778/jesya.v6i1.929",

    "Melissa, & Laulita, N. B. (2024). Drivers of purchase intention in "
    "cross-border e-commerce: The role of platform quality and trust. Journal of "
    "Enterprise and Development (JED), 6(3), 575–590. "
    "https://doi.org/10.20414/jed.v6i3.11288",

    "Purnamasari, I., & Suryandari, R. T. (2023). Effect of e-service quality on "
    "e-repurchase intention in Indonesia online shopping: E-satisfaction and "
    "e-trust as mediation variables. European Journal of Business and Management "
    "Research, 8(1), 155–161. https://doi.org/10.24018/ejbmr.2023.8.1.1766",

    "Putra, H. T., & Lestari, D. I. (2023). The influence of perceived service "
    "quality on purchase intention with trust plays a mediating role and "
    "perceived risk plays a moderating role in online shopping. Asian Journal "
    "of Economics, Business and Accounting, 23(8), 64–80. "
    "https://doi.org/10.9734/ajeba/2023/v23i8956",

    "Qalati, S. A., Vela, E. G., Li, W., Dakhan, S. A., Hong Thuy, T. T., & "
    "Merani, S. H. (2021). Effects of perceived service quality, website "
    "quality, and reputation on purchase intention: The mediating and moderating "
    "roles of trust and perceived risk in online shopping. Cogent Business & "
    "Management, 8(1), 1869363. "
    "https://doi.org/10.1080/23311975.2020.1869363",

    "Rita, P., Oliveira, T., & Farisa, A. (2019). The impact of e-service quality "
    "and customer satisfaction on customer behavior in online shopping. Heliyon, "
    "5(10), e02690. https://doi.org/10.1016/j.heliyon.2019.e02690",

    "Ruanguttamanun, C., & Peemanee, J. (2022). Causal relationship between "
    "e-service quality, online trust and purchase intentions on Lazada Group, an "
    "Asia’s leading e-commerce platform. Journal of Distribution Science, 20(1), "
    "13–26. https://doi.org/10.15722/jds.20.01.202201.13",

    "Sarstedt, M., Ringle, C. M., & Hair, J. F. (2021). Partial least squares "
    "structural equation modeling. Dalam C. Homburg, M. Klarmann, & A. Vomberg "
    "(Eds.), Handbook of market research (hlm. 587–632). Springer. "
    "https://doi.org/10.1007/978-3-319-57413-4_15",

    "Shmueli, G., Sarstedt, M., Hair, J. F., Cheah, J.-H., Ting, H., "
    "Vaithilingam, S., & Ringle, C. M. (2019). Predictive model assessment in "
    "PLS-SEM: Guidelines for using PLSpredict. European Journal of Marketing, "
    "53(11), 2322–2347. https://doi.org/10.1108/EJM-02-2019-0189",

    "Sunyoto, H. K., Gunawan, C. A., & Shrinithy, P. (2024). The measurement of "
    "consumers’ purchase intention in e-commerce by electronic service quality: "
    "Mediation test of e-satisfaction and e-trust. Abhigyan, 43(2), 123–142. "
    "https://doi.org/10.1177/09702385241282386",

    "Windyaswara, H. A., & Cokki, C. (2024). Fesyen digital: Studi tentang "
    "dampak citra merek, kualitas layanan elektronik, dan kepercayaan terhadap "
    "niat beli pada Uniqlo App. Jurnal Manajemen Bisnis dan Kewirausahaan, 8(1), "
    "110–123. https://doi.org/10.24912/jmbk.v8i1.28405",
]

for ref in REFS:
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    run = p.add_run(ref)
    set_run_font(run, size=12)

# ======================= LAMPIRAN =======================
heading(1, "LAMPIRAN", page_break=True)

heading(2, "Lampiran 1 Kisi-Kisi Kuesioner")
body(
    "Kuesioner menggunakan skala 1–10 (1 = sangat tidak setuju; 10 = sangat "
    "setuju). Daftar pernyataan disajikan pada Tabel A.1."
)
caption("Tabel A.1 Pernyataan Kuesioner")
KUESIONER = [
    ("OTR", "otr1", "Saya percaya platform e-commerce menjaga keamanan transaksi saya"),
    ("OTR", "otr2", "Saya percaya platform e-commerce bersikap jujur kepada konsumen"),
    ("OTR", "otr3", "Saya percaya platform e-commerce menepati janji layanan"),
    ("OTR", "otr4", "Saya yakin platform e-commerce dapat diandalkan"),
    ("OTR", "otr5", "Saya percaya informasi produk pada platform e-commerce akurat"),
    ("ESDQ", "esdq1", "Platform e-commerce merespons pertanyaan konsumen dengan cepat"),
    ("ESDQ", "esdq2", "Platform e-commerce menyediakan layanan yang akurat"),
    ("ESDQ", "esdq3", "Platform e-commerce mudah digunakan untuk berbelanja"),
    ("ESDQ", "esdq4", "Platform e-commerce memberikan layanan purna jual yang baik"),
    ("ESDQ", "esdq5", "Platform e-commerce siap membantu saat terjadi kendala"),
    ("PSR", "psr1", "Data pribadi saya terjamin kerahasiaannya saat bertransaksi"),
    ("PSR", "psr2", "Sistem pembayaran platform e-commerce aman dari penyalahgunaan"),
    ("PSR", "psr3", "Platform e-commerce melindungi transaksi dari penipuan"),
    ("PSR", "psr4", "Saya merasa aman memasukkan data kartu/rekening"),
    ("PSR", "psr5", "Platform e-commerce memiliki prosedur keamanan yang jelas"),
    ("CSAT", "csat1", "Saya puas dengan pengalaman berbelanja di platform ini"),
    ("CSAT", "csat2", "Produk yang diterima sesuai dengan yang dijanjikan"),
    ("CSAT", "csat3", "Pelayanan platform e-commerce memenuhi harapan saya"),
    ("CSAT", "csat4", "Saya puas dengan proses transaksi secara keseluruhan"),
    ("CSAT", "csat5", "Platform e-commerce memberikan nilai sesuai biaya yang dikeluarkan"),
    ("BIMG", "bimg1", "Platform e-commerce memiliki reputasi yang baik"),
    ("BIMG", "bimg2", "Platform e-commerce dikenal luas oleh konsumen"),
    ("BIMG", "bimg3", "Platform e-commerce memiliki citra yang dapat dipercaya"),
    ("BIMG", "bimg4", "Platform e-commerce memiliki kualitas layanan yang unggul"),
    ("BIMG", "bimg5", "Platform e-commerce memiliki citra yang berbeda dari pesaing"),
    ("PINT", "pint1", "Saya berniat membeli produk dari platform e-commerce ini"),
    ("PINT", "pint2", "Saya berencana melakukan pembelian ulang"),
    ("PINT", "pint3", "Saya akan merekomendasikan platform ini kepada orang lain"),
    ("PINT", "pint4", "Saya memilih platform ini sebagai pilihan utama berbelanja online"),
    ("PINT", "pint5", "Saya akan meningkatkan frekuensi belanja di platform ini"),
]
table(["Konstruk", "Kode", "Pernyataan"],
      [[k, c, t] for k, c, t in KUESIONER],
      widths=[2.2, 2.0, 9.8], center_cols={1}, font_size=9)
source_note()

heading(2, "Lampiran 2 Outer Loading dan VIF")
body(
    "Seluruh indikator memiliki outer loading di atas 0,70 dan VIF di bawah "
    "5,000 sehingga valid secara konvergen dan bebas multikolinearitas."
)
LOADING = [
    ("otr1", "0,899", "2,742"), ("otr2", "0,831", "2,304"),
    ("otr3", "0,859", "2,442"), ("otr4", "0,892", "3,688"),
    ("otr5", "0,858", "2,491"), ("esdq1", "0,799", "2,305"),
    ("esdq2", "0,837", "2,536"), ("esdq3", "0,831", "2,446"),
    ("esdq4", "0,899", "3,190"), ("esdq5", "0,790", "2,217"),
    ("psr1", "0,890", "2,937"), ("psr2", "0,881", "2,846"),
    ("psr3", "0,871", "2,617"), ("psr4", "0,830", "2,199"),
    ("psr5", "0,836", "2,190"), ("csat1", "0,873", "2,880"),
    ("csat2", "0,876", "3,275"), ("csat3", "0,899", "3,453"),
    ("csat4", "0,873", "2,760"), ("csat5", "0,868", "2,566"),
    ("bimg1", "0,844", "2,325"), ("bimg2", "0,853", "2,402"),
    ("bimg3", "0,886", "3,015"), ("bimg4", "0,848", "2,357"),
    ("bimg5", "0,844", "2,362"), ("pint1", "0,881", "3,089"),
    ("pint2", "0,875", "2,840"), ("pint3", "0,879", "2,882"),
    ("pint4", "0,876", "2,884"), ("pint5", "0,863", "2,650"),
]
caption("Tabel A.2 Outer Loading dan VIF")
table(["Indikator", "Outer Loading", "VIF"],
      [[a, b, c] for a, b, c in LOADING],
      widths=[4.0, 4.0, 4.0], center_cols={1, 2}, font_size=9)
source_note()

heading(2, "Lampiran 3 Pernyataan Data Simulasi dan Reproduksibilitas")
body(
    "Dataset yang dianalisis dalam mini paper ini merupakan data simulasi yang "
    "dibangkitkan secara komputasional menggunakan skrip "
    "generate_data.py dengan seed 20261208. Data bukan hasil survei lapangan dan "
    "tidak boleh dilaporkan sebagai temuan empiris. Data digunakan semata-mata "
    "untuk melatih prosedur analisis SEM."
)
body(
    "Seluruh hasil dapat direproduksi. Prosedur singkat: (1) jalankan "
    "generate_data.py untuk membangkitkan data; (2) jalankan check_data.py untuk "
    "memeriksa reliabilitas, validitas, dan signifikansi hipotesis; (3) buka "
    "METOPEN_UAS.amw pada AMOS untuk estimasi CB-SEM; dan (4) impor "
    "SmartPLS_Data_OnlineTrust.csv pada SmartPLS untuk estimasi PLS-SEM. Angka "
    "yang dilaporkan pada Bab IV bersumber dari output AMOS dan PLS-SEM yang "
    "tersimpan dalam repositori."
)

heading(2, "Lampiran 4 Dokumentasi Output CB-SEM (AMOS)")
body(
    "Dokumentasi berikut memuat tangkapan layar keluaran AMOS yang menjadi "
    "sumber angka pada Bab IV. Model struktural CB-SEM diestimasi dengan metode "
    "maximum likelihood dan menghasilkan indeks kecocokan CMIN/DF 1,202, CFI "
    "0,981, TLI 0,979, dan RMSEA 0,032."
)
screenshot_slot(
    os.path.join(ROOT, "figures", "lampiran_amos.png"),
    "Gambar A.1 Output Estimasi Model CB-SEM pada AMOS",
    "Tangkapan layar output AMOS disisipkan di sini (menyusul).",
)

heading(2, "Lampiran 5 Dokumentasi Output PLS-SEM (SmartPLS)")
body(
    "Dokumentasi berikut memuat tangkapan layar keluaran SmartPLS, meliputi "
    "diagram jalur hasil estimasi, nilai outer loading, reliabilitas konstruk, "
    "serta hasil bootstrapping yang menjadi dasar pengujian hipotesis pada "
    "Tabel 4.7."
)
_pls_shot = os.path.join(ROOT, "figures", "lampiran_smartpls.png")
if not os.path.exists(_pls_shot):
    _pls_shot = FIG_PLS
screenshot_slot(
    _pls_shot,
    "Gambar A.2 Diagram Jalur Hasil Estimasi PLS-SEM pada SmartPLS",
    "Tangkapan layar output SmartPLS disisipkan di sini (menyusul).",
)

doc.save(OUT)
print("saved:", OUT)
