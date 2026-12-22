# Traducere automată română → engleză cu un Transformer scris de la zero

Proiect pentru cursul Deep Learning 2026-2027, Universitatea din Craiova, tema 19 (5.1 Machine Translation).

Autor: Alberto-Ionuț Mitroi

## Conținut

| Fișier | Rol |
|---|---|
| `traducere_ro_en.ipynb` | tot experimentul: date, modele, antrenare, evaluare, figuri |
| `raport.docx` | raportul tehnic |
| `prezentare.pptx` | prezentarea de 15 minute, cu note de vorbit |
| `rezultate/` | tabelele și figurile generate de notebook |
| `verificare_scurgere.py` | măsoară suprapunerea dintre antrenare și test la o împărțire obișnuită |
| `requirements.txt` | versiunile folosite |

Se compară trei modele antrenate pe aceleași date: un RNN cu atenție (referință), un Transformer cu 4 capete de atenție și același Transformer cu un singur cap.

## Rezultate

| Model | Parametri | BLEU pe test |
|---|---|---|
| RNN cu atenție | 2,22 M | 29,8 ± 0,7 |
| Transformer, 4 capete | 2,25 M | 28,9 ± 0,5 |
| Transformer, 1 cap | 2,25 M | 28,0 ± 0,7 |

Medie și abatere standard pe 3 rulări. Diferențele sunt mici, deci arată tendințe. Un singur cuvânt necunoscut în propoziție reduce BLEU la aproximativ jumătate, indiferent de model.

## Rulare

### Google Colab
Se deschide [notebook-ul în Colab](https://colab.research.google.com/github/AlbertoMitroi/master-dl-machine-translation/blob/main/traducere_ro_en.ipynb), apoi Runtime → Run all. Datele se descarcă singure.

### Local
Necesită Python 3.13.

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter nbconvert --to notebook --execute --inplace traducere_ro_en.ipynb
```

Rularea completă durează aproximativ 20 de minute pe procesorul unui Mac M5.

Dacă descărcarea datelor eșuează, `ron-eng.zip` se ia manual de pe http://www.manythings.org/anki/ și se pune în `date/`.

## Surse

- Date: ManyThings.org, din proiectul Tatoeba, licență CC-BY 2.0.
- Model de referință: adaptat după tutorialul TensorFlow [Neural machine translation with attention](https://www.tensorflow.org/text/tutorials/nmt_with_attention).
- Transformer: Vaswani et al., [Attention Is All You Need](https://arxiv.org/abs/1706.03762), 2017.
