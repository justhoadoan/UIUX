"""Repackage the single-ledger HTML using the Android runtime supplied in the 1.3 APK."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

ANDROID = Path(__file__).resolve().parents[1]
WEB = ANDROID.parent / 'senahihi-html'
RELEASE = ANDROID / 'dist' / 'SoCho-Demo.apk'


def package(sdk, keystore, output):
    tools = sdk / 'build-tools' / '35.0.0'
    signer = tools / ('apksigner.bat' if os.name == 'nt' else 'apksigner')
    page = (WEB / 'prototype.html').read_bytes().replace(b'\r\n', b'\n')
    if b'window.soChoBack' not in page or b'function demoLedger()' not in page:
        raise ValueError('Expected the Sổ Chợ 1.3 single-ledger page')
    if not keystore.is_file():
        raise FileNotFoundError(f'Missing Android debug keystore: {keystore}')

    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as work:
        stage = Path(work)
        unsigned = stage / 'unsigned.apk'
        with ZipFile(RELEASE) as source, ZipFile(unsigned, 'w') as out:
            for entry in source.infolist():
                if entry.filename.startswith('META-INF/'):
                    continue
                data = page if entry.filename == 'assets/index.html' else source.read(entry)
                out.writestr(entry.filename, data, compress_type=entry.compress_type)

        aligned = stage / 'aligned.apk'
        signed = stage / RELEASE.name
        subprocess.run([tools / 'zipalign', '4', unsigned, aligned], check=True)
        subprocess.run([signer, 'sign', '--ks', keystore, '--ks-key-alias', 'androiddebugkey',
                        '--ks-pass', 'pass:android', '--out', signed, aligned], check=True)
        subprocess.run([signer, 'verify', signed], check=True)
        with ZipFile(signed) as package_file:
            if package_file.read('assets/index.html') != page:
                raise ValueError('Packaged HTML does not match the source')
        html = signed.with_suffix('.html')
        html.write_bytes(page)
        html.replace(output / html.name)
        signed.replace(output / signed.name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('sdk', type=Path)
    parser.add_argument('keystore', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    package(args.sdk, args.keystore, args.output)
