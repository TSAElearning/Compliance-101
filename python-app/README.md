# Compliance Route 101: Puerto Rico Agency Tour (Python)

An interactive desktop version of the course. A map of Puerto Rico shows eight
simulated government agencies. Click a building to enter that agency's
**Learning Department**: three short lessons, a two-question knowledge check,
and a badge. Visit all eight to unlock the certificate.

![Map](screenshots/map.png)
![Learning Department](screenshots/learning-department.png)

## Run it
```bash
cd python-app
pip install -r requirements.txt
python pr_compliance_map.py
```
Requires Python 3.9+ on Windows, macOS or Linux.

## Agencies on the map
| # | Agency | City | Learning Department topic |
|---|--------|------|---------------------------|
| 1 | Departamento de Hacienda | San Juan | Financial integrity & accurate records |
| 2 | Oficina de Ética Gubernamental | Caguas | Conflicts of interest |
| 3 | Departamento de Salud | Ponce | Privacy & confidential information |
| 4 | Departamento de Educación | Mayagüez | Gifts, favors & hospitality |
| 5 | Departamento de Justicia | Arecibo | Speaking up & non-retaliation |
| 6 | Departamento del Trabajo y Recursos Humanos | Humacao | Respectful & safe workplace |
| 7 | Oficina del Contralor | Aguadilla | Procurement & anti-corruption |
| 8 | Servicio de Innovación y Tecnología | Guayama | Cybersecurity & data protection |

## Controls
- **Mouse**: hover a building to preview it, click to enter
- **1-8**: open an agency from the map
- **Enter / →**: next step, **←**: previous step, **1-4**: answer a question
- **Esc**: go back (department → map → title → quit)

## Editing content
All text, questions, answers, badges, map positions and colors are in
`agencies.py`. Add or change an agency there; the map picks it up
automatically (number keys cover the first eight).

Progress and points are saved to `progress.json` next to the script. Use
**Reset progress** on the map, or delete the file, to start over.

> Production note: this is a training simulation. Scenarios, policies,
> reporting channels and answers should be reviewed and approved by
> subject-matter experts before release.
