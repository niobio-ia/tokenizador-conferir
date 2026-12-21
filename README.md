# Como conferir o tokenizador do Nióbio

[Português](#pt) · [English](#en) · [Español](#es)

<a id="pt"></a>

## Português

No artigo [Nosso primeiro tokenizador gasta 22% menos pedaços em português](https://niobio.si/artigos/tokenizador.html) publicamos uma tabela. Este repositório mostra como conferir cada número.

### 1. Refaça a medição dos outros tokenizadores

Os textos de teste são públicos. São os primeiros 20 MB de cada um destes arquivos, na ordem em que aparecem:

| Idioma | Arquivo |
|---|---|
| Português | `HuggingFaceFW/fineweb-2`, `data/por_Latn/test/000_00000.parquet` |
| Espanhol | `HuggingFaceFW/fineweb-2`, `data/spa_Latn/test/000_00000.parquet` |
| Inglês | `HuggingFaceFW/fineweb-edu`, `sample/10BT/013_00000.parquet` |

```bash
pip install -r requirements.txt
python medir.py
```

Leva menos de um minuto em um computador comum e baixa cerca de 60 MB. O programa mostra os números do Llama 3.2, do Qwen 2.5 e do Tucano e confere a impressão digital de cada arquivo. Se os seus números baterem com os do artigo, a régua é a mesma que usamos.

### 2. Impressão digital do nosso arquivo

Medimos estes arquivos em 21/12/2026. A impressão digital (SHA-256) muda se qualquer letra do arquivo mudar.

| Versão | SHA-256 |
|---|---|
| Nióbio, 64 mil pedaços | `ae99ccbb5653170b4cc124349cea684e59fc8db25b46b591af0f9af6eab9e469` |
| Nióbio, 49 mil pedaços | `a0a47118775ce16ba83b48bb10137033ffb8d767d9e1f2678dc97b1d94c16a50` |
| Nióbio, só português | `996de460558a5538ba2e6d7f19edc9bc179d6e1cdfacf2b82abba973701e0f16` |

O arquivo vai ser publicado junto com os primeiros modelos. Nesse dia, rode `python medir.py tokenizer.json`. O programa confere a impressão digital e mede o arquivo nos mesmos textos.

### 3. Teste com o seu texto

Na [página de teste](https://huggingface.co/spaces/alex-barreto/teste-tokenizador) você cola um texto e vê como o Nióbio, o Llama, o Qwen e o Tucano cortam cada palavra. A página mostra a impressão digital do arquivo em uso.

### O que este repositório não tem

A receita do tokenizador, ou seja, a mistura de textos e as regras de corte, continua fechada até a publicação dos modelos.

---

<a id="en"></a>

## English

In the article [Our first tokenizer uses 22% fewer pieces in Portuguese](https://niobio.si/en/articles/tokenizer.html) we published a table. This repository shows how to check each number.

### 1. Re-run the measurement of the other tokenizers

The test texts are public. They are the first 20 MB of each file below, in the order they appear:

| Language | File |
|---|---|
| Portuguese | `HuggingFaceFW/fineweb-2`, `data/por_Latn/test/000_00000.parquet` |
| Spanish | `HuggingFaceFW/fineweb-2`, `data/spa_Latn/test/000_00000.parquet` |
| English | `HuggingFaceFW/fineweb-edu`, `sample/10BT/013_00000.parquet` |

```bash
pip install -r requirements.txt
python medir.py
```

It takes under a minute on an ordinary computer and downloads about 60 MB. The script prints the numbers for Llama 3.2, Qwen 2.5 and Tucano and checks the fingerprint of each file. If your numbers match the article, you are using the same yardstick we did.

### 2. Fingerprint of our file

We measured these files on December 21, 2026. The fingerprint (SHA-256) changes if a single character of the file changes.

| Version | SHA-256 |
|---|---|
| Nióbio, 64,000 pieces | `ae99ccbb5653170b4cc124349cea684e59fc8db25b46b591af0f9af6eab9e469` |
| Nióbio, 49,000 pieces | `a0a47118775ce16ba83b48bb10137033ffb8d767d9e1f2678dc97b1d94c16a50` |
| Nióbio, Portuguese only | `996de460558a5538ba2e6d7f19edc9bc179d6e1cdfacf2b82abba973701e0f16` |

The file will be released together with the first models. On that day, run `python medir.py tokenizer.json`. The script checks the fingerprint and measures the file on the same texts.

### 3. Try it with your own text

On the [test page](https://huggingface.co/spaces/alex-barreto/teste-tokenizador) you paste a text and see how Nióbio, Llama, Qwen and Tucano cut each word. The page shows the fingerprint of the file in use.

### What this repository does not include

The tokenizer recipe, meaning the text mix and the splitting rules, stays closed until the models are released.

---

<a id="es"></a>

## Español

En el artículo [Nuestro primer tokenizador gasta un 22% menos de piezas en portugués](https://niobio.si/es/articulos/tokenizador.html) publicamos una tabla. Este repositorio muestra cómo comprobar cada número.

### 1. Repita la medición de los otros tokenizadores

Los textos de prueba son públicos. Son los primeros 20 MB de cada uno de estos archivos, en el orden en que aparecen:

| Idioma | Archivo |
|---|---|
| Portugués | `HuggingFaceFW/fineweb-2`, `data/por_Latn/test/000_00000.parquet` |
| Español | `HuggingFaceFW/fineweb-2`, `data/spa_Latn/test/000_00000.parquet` |
| Inglés | `HuggingFaceFW/fineweb-edu`, `sample/10BT/013_00000.parquet` |

```bash
pip install -r requirements.txt
python medir.py
```

Tarda menos de un minuto en una computadora común y descarga unos 60 MB. El programa muestra los números de Llama 3.2, Qwen 2.5 y Tucano y comprueba la huella digital de cada archivo. Si sus números coinciden con los del artículo, la regla es la misma que usamos.

### 2. Huella digital de nuestro archivo

Medimos estos archivos el 21 de diciembre de 2026. La huella digital (SHA-256) cambia si cambia cualquier letra del archivo.

| Versión | SHA-256 |
|---|---|
| Nióbio, 64 mil piezas | `ae99ccbb5653170b4cc124349cea684e59fc8db25b46b591af0f9af6eab9e469` |
| Nióbio, 49 mil piezas | `a0a47118775ce16ba83b48bb10137033ffb8d767d9e1f2678dc97b1d94c16a50` |
| Nióbio, solo portugués | `996de460558a5538ba2e6d7f19edc9bc179d6e1cdfacf2b82abba973701e0f16` |

El archivo se publicará junto con los primeros modelos. Ese día, ejecute `python medir.py tokenizer.json`. El programa comprueba la huella digital y mide el archivo con los mismos textos.

### 3. Pruebe con su propio texto

En la [página de prueba](https://huggingface.co/spaces/alex-barreto/teste-tokenizador) usted pega un texto y ve cómo Nióbio, Llama, Qwen y Tucano cortan cada palabra. La página muestra la huella digital del archivo en uso.

### Lo que este repositorio no incluye

La receta del tokenizador, es decir, la mezcla de textos y las reglas de corte, sigue cerrada hasta la publicación de los modelos.
