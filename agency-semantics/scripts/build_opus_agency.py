import gzip, io, re, zipfile, os
D = "data/raw/opus"
EN = re.compile(r"\bagency\b|\bagencies\b|\bagentic\b|\bagentive\b|\bdisempower\w*|\bempower\w*", re.I)
DE = re.compile(r"Selbstbestimmung|Entscheidungsfreiheit|Entscheidungsgewalt|Handlungsfähigkeit|Handlungsmacht|Mündigkeit|Eigenverantwortung|Selbstwirksamkeit", re.I)
out = gzip.open(os.path.join(D, "agency_parallel.tsv.gz"), "wt", encoding="utf-8", newline="\n")
out.write("corpus\tlang\ten\txx\n")
def lines(z, name):
    with z.open(name) as f:
        data = io.TextIOWrapper(f, encoding="utf-8", newline="\n").read()
    return data.split("\n")
for corpus in ("TED2020", "News-Commentary"):
    for lang in ("de", "fr", "it"):
        pair = "de-en" if lang == "de" else "en-" + lang
        z = zipfile.ZipFile(os.path.join(D, f"{corpus}_{pair}.zip"))
        en = lines(z, f"{corpus}.{pair}.en"); xx = lines(z, f"{corpus}.{pair}.{lang}")
        assert len(en) == len(xx), (corpus, lang, len(en), len(xx))
        for e, x in zip(en, xx):
            if EN.search(e) or (lang == "de" and DE.search(x)):
                out.write("\t".join([corpus, lang, e.replace("\t", " ").replace("\r", " "), x.replace("\t", " ").replace("\r", " ")]) + "\n")
out.close()
