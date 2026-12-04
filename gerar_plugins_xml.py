#!/usr/bin/env python3
"""Gera plugins.xml para o repositório customizado do QGIS a partir de metadata.txt ou de um .zip."""

import argparse
import configparser
from datetime import datetime, timezone
import os
import sys
from xml.sax.saxutils import escape
import zipfile

DEFAULT_REPO = "guedeszx1/qgis-agente-versoes"
PACKAGE_NAME = "qgis_agente"


def read_metadata_from_file(path: str) -> configparser.ConfigParser:
    cp = configparser.ConfigParser()
    with open(path, "r", encoding="utf-8") as f:
        cp.read_file(f)
    return cp


def read_metadata_from_zip(zip_path: str) -> configparser.ConfigParser:
    cp = configparser.ConfigParser()
    with zipfile.ZipFile(zip_path, "r") as zf:
        candidates = [n for n in zf.namelist() if n.endswith("/metadata.txt") or n == "metadata.txt"]
        if not candidates:
            raise FileNotFoundError(f"metadata.txt não encontrado em {zip_path}")
        candidates.sort(key=len)
        with zf.open(candidates[0]) as f:
            text = f.read().decode("utf-8")
        cp.read_string(text)
    return cp


def build_plugins_xml(
    cp: configparser.ConfigParser,
    repo: str = DEFAULT_REPO,
    tag: str = "",
    download_url: str = "",
) -> str:
    sec = "general"
    name = cp.get(sec, "name", fallback="QGIS Agente")
    version = cp.get(sec, "version").strip()
    qgis_min = cp.get(sec, "qgisMinimumVersion", fallback="3.28").strip()
    qgis_max = cp.get(sec, "qgisMaximumVersion", fallback="4.99").strip()
    description = cp.get(sec, "description", fallback="")
    about = cp.get(sec, "about", fallback="")
    author = cp.get(sec, "author", fallback="Rafael Guedes")
    tags = cp.get(sec, "tags", fallback="")
    experimental = cp.get(sec, "experimental", fallback="True").strip()
    deprecated = cp.get(sec, "deprecated", fallback="False").strip()
    homepage = cp.get(sec, "homepage", fallback=f"https://github.com/{repo}")

    file_name = f"{PACKAGE_NAME}.{version}.zip"
    release_tag = tag.strip() or f"v{version}"
    if not download_url:
        download_url = f"https://github.com/{repo}/releases/download/{release_tag}/{file_name}"

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<plugins>
  <pyqgis_plugin name="{escape(name)}" version="{escape(version)}">
    <description>{escape(description)}</description>
    <about>{escape(about)}</about>
    <version>{escape(version)}</version>
    <qgis_minimum_version>{escape(qgis_min)}</qgis_minimum_version>
    <qgis_maximum_version>{escape(qgis_max)}</qgis_maximum_version>
    <homepage>{escape(homepage)}</homepage>
    <file_name>{escape(file_name)}</file_name>
    <package_name>{PACKAGE_NAME}</package_name>
    <author_name>{escape(author)}</author_name>
    <download_url>{escape(download_url)}</download_url>
    <uploaded_by>{escape(author)}</uploaded_by>
    <create_date>{now_iso}</create_date>
    <update_date>{now_iso}</update_date>
    <experimental>{escape(experimental)}</experimental>
    <deprecated>{escape(deprecated)}</deprecated>
    <tags>{escape(tags)}</tags>
  </pyqgis_plugin>
</plugins>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera plugins.xml para repositório customizado QGIS.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--metadata", help="Caminho para metadata.txt")
    src.add_argument("--zip", help="Caminho para o arquivo .zip do plugin")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="Repositório GitHub (dono/nome)")
    parser.add_argument("--tag", default="", help="Tag da release (padrão: v<versão>)")
    parser.add_argument("--download-url", default="", help="URL explícita do asset .zip")
    parser.add_argument("--output", default="plugins.xml", help="Arquivo de saída (padrão: plugins.xml)")
    args = parser.parse_args()

    cp = read_metadata_from_zip(args.zip) if args.zip else read_metadata_from_file(args.metadata)
    xml_text = build_plugins_xml(cp, repo=args.repo, tag=args.tag, download_url=args.download_url)

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(xml_text)
    print(f"Gerado {args.output} (versão {cp.get('general', 'version').strip()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
