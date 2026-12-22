# Traducere automată română → engleză cu un Transformer scris de la zero

Proiect pentru cursul Deep Learning 2026-2027, Universitatea din Craiova, tema 19 (5.1 Machine Translation).

Autor: Alberto-Ionuț Mitroi

## Conținut

| Fișier | Rol |
|---|---|
| `traducere_ro_en.ipynb` | tot experimentul: date, modele, antrenare, evaluare, figuri |
| `rezultate/` | tabelele și figurile generate de notebook |
| `requirements.txt` | versiunile folosite |

Se compară trei modele antrenate pe aceleași date: un RNN cu atenție (referință), un Transformer cu 4 capete de atenție și același Transformer cu un singur cap.

## Rulare

### Google Colab
Se deschide notebook-ul, apoi Runtime → Run all. Datele se descarcă singure.

### Local
Necesită Python 3.13.

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter nbconvert --to notebook --execute --inplace traducere_ro_en.ipynb
```

Dacă descărcarea datelor eșuează, `ron-eng.zip` se ia manual de pe http://www.manythings.org/anki/ și se pune în `date/`.

## Surse

- Date: ManyThings.org, din proiectul Tatoeba, licență CC-BY 2.0.
- Model de referință: adaptat după tutorialul TensorFlow [Neural machine translation with attention](https://www.tensorflow.org/text/tutorials/nmt_with_attention).
- Transformer: Vaswani et al., [Attention Is All You Need](https://arxiv.org/abs/1706.03762), 2017.
