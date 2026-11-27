"""Gera o currículo público a partir de src/data/profile.ts.

Requer Python 3, reportlab e Node.js com suporte a --experimental-strip-types.
"""
import json
import subprocess
from pathlib import Path
from html import escape

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, PageBreak

ROOT = Path(__file__).resolve().parents[1]
profile = json.loads(subprocess.check_output([
    'node', '--experimental-strip-types', '--input-type=module', '-e',
    "import { profile } from './src/data/profile.ts'; process.stdout.write(JSON.stringify(profile));",
], cwd=ROOT, encoding='utf-8'))
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='ResumeText', fontName='Helvetica', fontSize=10,
                          leading=14, spaceAfter=6))
styles.add(ParagraphStyle(name='ResumeHeading', fontName='Helvetica-Bold', fontSize=12,
                          leading=16, textColor=colors.HexColor('#123f3b'),
                          spaceBefore=12, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle(name='ResumeJob', parent=styles['ResumeText'], keepWithNext=True))
story = []


def paragraph(text, style='ResumeText'):
    story.append(Paragraph(escape(text), styles[style]))


paragraph(profile['name'], 'Title')
paragraph(profile['role'])
paragraph(f"{profile['location']} | {profile['email']}")
for link in profile['links']:
    story.append(Paragraph(
        f'{escape(link["label"])}: <link href="{escape(link["href"], quote=True)}">'
        f'{escape(link["href"])}</link>', styles['ResumeText']))
paragraph('Resumo profissional', 'ResumeHeading')
paragraph(profile['intro'])
paragraph('Experiência profissional', 'ResumeHeading')
for index, item in enumerate(profile['experience']):
    if index == 3:
        story.append(PageBreak())
        paragraph('Experiência profissional — continuação', 'ResumeHeading')
    paragraph(f"{item['company']} | {item['role']}", 'ResumeJob')
    job_details = [item['period']]
    if item.get('location'):
        job_details.append(item['location'])
    paragraph(' | '.join(job_details), 'ResumeJob')
    for highlight in item['highlights']:
        paragraph('• ' + highlight)
    story.append(Spacer(1, 6))
paragraph('Formação acadêmica', 'ResumeHeading')
paragraph(profile['education'])
paragraph('Competências técnicas', 'ResumeHeading')
for group in profile['skillGroups']:
    paragraph(f"{group['title']}: {', '.join(group['skills'])}.")
paragraph('Idiomas', 'ResumeHeading')
for language in profile['languages']:
    paragraph(f"{language['name']}: {language['description']}")
output = ROOT / 'public' / 'curriculo-miqueias-penha.pdf'
SimpleDocTemplate(str(output), pagesize=(595.28, 841.89), leftMargin=42,
                  rightMargin=42, topMargin=35, bottomMargin=35,
                  title=f"Currículo — {profile['name']}", author=profile['name']).build(story)
print(output)
