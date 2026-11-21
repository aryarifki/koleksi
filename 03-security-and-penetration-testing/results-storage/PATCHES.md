# Patch lokal — upstream `crazyMarky/pentest-skills`

Sumber: https://github.com/crazyMarky/pentest-skills (commit `616feed`)
Dipasang: 2026-10-28
Tujuan: membuat skill dapat dijalankan (upstream memiliki 4 file yang gagal `py_compile`).

| File | Masalah upstream | Perbaikan |
| :--- | :--- | :--- |
| `results-storage/scripts/storage_api.py` | Seluruh newline hilang → 29 KB dalam 2 baris, tidak bisa di-parse | Ditulis ulang sebagai implementasi bersih dengan kontrak API yang sama (schema `db_manager.py` tidak diubah) |
| `results-storage/scripts/report_generator.py` | `from .db_manager import ...` gagal saat dipakai sebagai script | Fallback ke import absolut |
| `results-storage/scripts/query_builder.py` | Sama seperti di atas | Fallback ke import absolut |
| `recon-subdomain/scripts/merge_subdomains.py` | Indentasi salah di `is_wildcard()`; kutip rusak di `nargs='+",` | Indentasi & kutip diperbaiki |
| `exploit-file-download/scripts/file_download_tester.py` | `epilog="` dengan newline mentah; `sum(... if r[1] if r[1] else 0)` | Triple-quote + ekspresi diperbaiki |
| `exploit-xss/scripts/websocket_xss_tester.py` | String payload dengan kutip tidak di-escape | Kutip diperbaiki |
| `exploit-lfi/scripts/lfi_detector.py` | `SyntaxWarning` escape sequence | Backslash diperbaiki |

Tidak ada perubahan pada payload, logika deteksi, atau ambang severity. Perbaikan hanya pada hal yang membuat file tidak bisa di-import/dijalankan.

Verifikasi: seluruh `*.py` lolos `python3 -m py_compile`; smoke test `StorageAPI` (simpan 3 tipe vuln + port scan), `get_vulnerabilities`, `get_subsystem_statistics`, `get_host_summary`, `generate_markdown_report`, dan `generate_json_report` berhasil.
