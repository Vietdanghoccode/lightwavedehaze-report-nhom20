#!/usr/bin/env python3
"""Extract unchanged source figures and redraw charts from recorded measurements.

Usage: python scripts/prepare_assets.py [--slides PATH] [--paper PATH]
Dependencies: pymupdf, matplotlib. No training or simulated model outputs.
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
METHODS = ["DCP", "CAP", "GridDehazeNet", "MB-TaylorFormer V2", "UDPNet", "WDMamba", "LightWaveDehaze"]
# Main paper, Tables 3 and 4: PSNR, SSIM, FPS. Keep the displayed source values.
RESULTS = {
    "SOTS-ITS": [(21.700,.8915,7.8008),(22.760,.8833,4.1056),(32.210,.9860,18.375),(35.610,.9873,3.6658),(37.540,.9919,3.070),(30.310,.9686,27.5926),(29.727,.9691,34.628)],
    "SOTS-OTS": [(17.100,.8623,8.1214),(21.440,.9211,4.2621),(31.470,.9840,18.787),(35.390,.9879,3.7802),(35.260,.9877,3.2085),(32.350,.9739,28.1226),(31.550,.9749,37.580)],
    "I-HAZE": [(11.500,.5886,8.9836),(15.120,.7348,4.7128),(14.400,.7230,19.874),(11.090,.4775,4.4712),(11.940,.5247,4.2184),(15.480,.8078,32.448),(20.003,.8137,42.580)],
    "O-HAZE": [(14.300,.5722,6.4763),(16.780,.6511,3.9736),(17.320,.6630,15.273),(18.230,.7552,3.6894),(18.270,.7540,3.2984),(27.250,.9078,16.274),(27.860,.9113,17.375)],
}
# Main paper, Tables 7--14, including repeated default rows (23 configurations).
ABLATIONS = {
    "stages": [("LFRN + IWT",26.124,.9499,51.240),("LFRN + DEN",29.312,.9664,36.020),("Full",29.727,.9691,34.628)],
    "input": [("Haar LL",29.727,.9691,34.628),("Direct RGB",29.880,.9698,12.850)],
    "mixer": [("Mamba",29.727,.9691,34.628),("Global MHSA",31.274,.9702,14.900)],
    "lfrn": [("[1,1,1,2]",28.840,.9635,40.200),("[1,2,2,4]",29.727,.9691,34.628),("[2,3,3,6]",30.110,.9714,25.450)],
    "den": [("1 U-Block",28.376,.9668,37.180),("2 U-Blocks",29.727,.9691,34.628),("4 U-Blocks",29.893,.9700,23.460)],
    "adapters": [("None",29.312,.9664,36.020),("Feature",29.583,.9680,35.110),("Detail",29.446,.9672,35.720),("Both",29.727,.9691,34.628)],
    "fourier": [("Spatial only",29.438,.9673,36.160),("Spatial + Fourier",29.727,.9691,34.628)],
    "loss": [("MSE",29.408,.9667,34.628),("MSE + L1",29.526,.9675,34.628),("MSE + Edge",29.614,.9686,34.628),("All terms",29.727,.9691,34.628)],
}


def qss(psnr, fps):
    return fps * 10 ** (psnr / 10) / 255 ** 2


def extract(doc, page, target, manifest, source):
    images = doc[page - 1].get_images(full=True)
    if len(images) != 1:
        raise ValueError(f"Expected one image on source page {page}, got {len(images)}")
    image = doc.extract_image(images[0][0])
    path = ROOT / target
    path.write_bytes(image["image"])
    manifest.append({"file": target, "source": source, "page": page,
                     "width": image["width"], "height": image["height"],
                     "operation": "embedded image extraction; no trace modification"})


def save(fig, name):
    fig.savefig(ROOT / "figures/experiments" / (name + ".pdf"), bbox_inches="tight")
    plt.close(fig)


def charts():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42})
    colors = ["#8e8e8e", "#b9956b", "#407aa5", "#9c6899", "#af614d", "#496c58", "#007f86"]
    markers = ["o", "s", "^", "v", "P", "D", "*"]
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    for ax, (dataset, rows) in zip(axes.flat, RESULTS.items()):
        for i, (p, s, f) in enumerate(rows):
            ax.scatter(f, p, color=colors[i], marker=markers[i], s=115 if i == 6 else 45,
                       label=METHODS[i], edgecolor="white", linewidth=.4, zorder=3)
        ax.set(title=dataset, xlabel="FPS (log scale)", ylabel="PSNR (dB)", xscale="log")
        ax.set_xticks([3, 5, 10, 20, 40], labels=["3", "5", "10", "20", "40"])
        ax.grid(alpha=.17)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(.5,-.06), frameon=False)
    fig.tight_layout()
    save(fig, "quality_speed")
    fig, axes = plt.subplots(2, 2, figsize=(10, 6.5))
    for ax, (dataset, rows) in zip(axes.flat, RESULTS.items()):
        vals = [qss(p, f) for p, _, f in rows]
        ax.barh(range(7), vals, color=colors)
        ax.set_yticks(range(7), ["DCP","CAP","Grid","MB-T V2","UDP","WDMamba","LightWave"])
        ax.invert_yaxis()
        ax.set(title=dataset, xlabel="QSS (8-bit convention)")
        ax.grid(axis="x", alpha=.17)
    fig.tight_layout()
    save(fig, "qss_comparison")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    names = ["Grid", "MB-T V2", "UDP total", "WDMamba", "LightWave"]
    for ax, vals, title in zip(axes, [[.958,7.296,111.061,11.256,7.458], [46.874,186.799,627.661,38.840,28.570]], ["Parameters (M)", "GFLOPs"]):
        bars=ax.bar(names, vals, color=[colors[i] for i in [2,3,4,5,6]])
        ax.set(yscale="log", ylabel=title)
        ax.tick_params(axis="x", rotation=25)
        for bar, v in zip(bars, vals):
            ax.annotate(f"{v:.3f}", (bar.get_x()+bar.get_width()/2,v), ha="center", va="bottom", fontsize=8, xytext=(0,3), textcoords="offset points")
        ax.set_ylim(top=max(vals)*2.5)
        ax.grid(axis="y", alpha=.17)
    fig.tight_layout()
    save(fig, "model_cost")
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.5))
    for ax, idx, title in zip(axes, [1,3,4], ["DEN depth", "Adapters", "Loss terms"]):
        group = ["den","adapters","loss"][[1,3,4].index(idx)]
        rows=ABLATIONS[group]
        vals=[qss(r[1],r[3]) for r in rows]
        ax.bar(range(len(rows)), vals, color=["#007f86" if abs(v-qss(29.727,34.628))<1e-9 else "#9bb7ba" for v in vals])
        ax.set_xticks(range(len(rows)), [r[0] for r in rows], rotation=28, ha="right")
        ax.set(title=title, ylabel="QSS", ylim=(0,.56))
        ax.grid(axis="y", alpha=.17)
    fig.tight_layout()
    save(fig, "ablation_qss")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.7))
    for key, marker, color in [("stages","o","#407aa5"),("den","s","#af614d"),("lfrn","^","#496c58")]:
        rows=ABLATIONS[key]
        axes[0].plot([r[3] for r in rows],[r[1] for r in rows],marker=marker,color=color,label=key.upper())
    axes[0].set(xlabel="FPS",ylabel="PSNR (dB)",title="Architecture variants on SOTS-ITS")
    axes[0].legend(frameon=False)
    axes[0].grid(alpha=.17)
    ds=list(RESULTS)
    gains=[100*(RESULTS[d][-1][2]/RESULTS[d][-2][2]-1) for d in ds]
    axes[1].bar(ds,gains,color="#007f86")
    axes[1].set(ylabel="FPS gain (%)",title="LightWaveDehaze vs WDMamba",ylim=(0,40))
    for i,v in enumerate(gains): axes[1].text(i,v+.8,f"{v:.2f}%",ha="center")
    fig.tight_layout()
    save(fig,"ablation_speed")


def tables_and_data():
    data_dir=ROOT/"data"
    data_dir.mkdir(exist_ok=True)
    with (data_dir/"benchmark.csv").open("w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["dataset","method","psnr_db","ssim","fps","qss_recomputed","source"])
        for dataset,rows in RESULTS.items():
            lines=[r"\begin{table}[htbp]",r"\centering\small",r"\caption[Kết quả trên "+dataset+r".]{Kết quả trên "+dataset+r" theo bản ghi dự án trong bài báo nguồn; QSS được tính lại từ PSNR và FPS.}",r"\label{tab:"+dataset.lower()+r"}",r"\begin{tabularx}{\linewidth}{@{}Yrrrr@{}}",r"\toprule",r"Phương pháp & PSNR (dB) & SSIM & FPS & QSS \\",r"\midrule"]
            maxima=[max(r[i] for r in rows) for i in range(3)]
            for method,(p,s,fps) in zip(METHODS,rows):
                q=qss(p,fps)
                writer.writerow([dataset,method,f"{p:.3f}",f"{s:.4f}",f"{fps:.4f}",f"{q:.9f}","main (1).pdf, Tables 3--4"])
                values=[f"{p:.3f}",f"{s:.4f}",f"{fps:.4f}",f"{q:.5f}"]
                for i,v in enumerate([p,s,fps]):
                    if v==maxima[i]: values[i]=r"\textbf{"+values[i]+"}"
                if method==METHODS[-1]: values[-1]=r"\textbf{"+values[-1]+"}"
                lines.append(method+" & "+" & ".join(values)+r" \\")
            lines.extend([r"\bottomrule",r"\end{tabularx}",r"\end{table}"])
            (ROOT/"tables/lightwave"/(dataset.lower()+".tex")).write_text("\n".join(lines)+"\n")
    with (data_dir/"ablation.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["study","configuration","psnr_db","ssim","fps","qss_recomputed","delta_qss_percent"])
        ref=qss(29.727,34.628)
        for group, rows in ABLATIONS.items():
            for name,p,s,fps in rows:
                q=qss(p,fps)
                w.writerow([group,name,p,s,fps,f"{q:.9f}",f"{100*(q/ref-1):.4f}"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slides",default="/home/viet/Downloads/LIGHTWAVEDEHAZE.pdf")
    parser.add_argument("--paper",default="/home/viet/Downloads/main (1).pdf")
    args=parser.parse_args()
    for d in ["figures/architecture","figures/experiments","figures/training","tables/lightwave","data"]:
        (ROOT/d).mkdir(parents=True,exist_ok=True)
    manifest=[]
    # Keep the existing cover logo untouched; strip only its invalid ICC metadata
    # in a lossless RGB copy for xdvipdfmx. Pixel values remain identical.
    with Image.open(ROOT/"figures/uet.jpg") as logo:
        rgb=Image.frombytes("RGB",logo.size,logo.convert("RGB").tobytes())
        rgb.save(ROOT/"figures/architecture/uet_rgb.png")
    slides=pymupdf.open(args.slides)
    for page,name in [(6,"wavelet_bands"),(7,"inherited_ll_swap"),(9,"source_pipeline"),(10,"source_lfrn"),(11,"source_den"),(12,"source_backprop")]:
        extract(slides,page,f"figures/architecture/{name}.png",manifest,Path(args.slides).name)
    # Paper's MSE image restores the clipped axis title; no numerical trace changes.
    paper=pymupdf.open(args.paper)
    for image,name in zip(paper[9].get_images(full=True),["psnr","ssim","mse"]):
        asset=paper.extract_image(image[0])
        target=f"figures/training/{name}.png"
        (ROOT/target).write_bytes(asset["image"])
        manifest.append({"file":target,"source":Path(args.paper).name,"page":10,
                         "operation":"embedded image extraction; unchanged source traces"})
    (ROOT/"data/figure_sources.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
    tables_and_data()
    charts()
    print("Extracted 9 source figures, generated 5 chart PDFs, 4 tables and 2 measurement CSVs.")


if __name__=="__main__":
    main()
