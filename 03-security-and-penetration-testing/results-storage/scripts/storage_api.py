#!/usr/bin/env python3
"""
Storage API for Pentest Results

Main interface for storing and querying penetration testing data.
Supports an optional Subsystem > Host hierarchy for flexible data organization.

NOTE: upstream `storage_api.py` in crazyMarky/pentest-skills ships with all
newlines stripped (unparseable). This file is a clean reimplementation of the
same public contract, limited to the methods actually used by the bundled
skills and report generator. Stored schema is unchanged (see db_manager.py).
"""

import json
import logging
import sqlite3
from datetime import datetime
from typing import Any, Dict, List, Optional

try:
    from .db_manager import ResultsDatabase
except ImportError:
    from db_manager import ResultsDatabase

logger = logging.getLogger(__name__)


class StorageAPI:
    """Store and query pentest results in SQLite.

    Methods mirror the original upstream API: subsystem/host management,
    vulnerability storage (generic + per-type convenience wrappers), port scan
    storage, queries and statistics.
    """

    SEVERITY_LEVELS = ["Critical", "High", "Medium", "Low", "Info"]
    VULN_TYPES = [
        "sqli", "xss", "lfi", "rfi", "ssrf", "xxe", "file_download",
        "command_injection", "csrf", "open_redirect", "path_traversal",
        "insecure_deserialization", "weak_auth", "info_disclosure", "other",
    ]

    def __init__(self, db_path: str = "./data/results.db"):
        self.db = ResultsDatabase(db_path)
        logger.info("StorageAPI initialized with database: %s", db_path)

    # ------------------------------------------------------------------
    # Subsystem management
    # ------------------------------------------------------------------
    def create_subsystem(self, name: str, description: str = "",
                         subnet_range: str = "") -> int:
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO subsystems (name, description, subnet_range) VALUES (?, ?, ?)",
                (name, description, subnet_range),
            )
            conn.commit()
            return cur.lastrowid

    def get_or_create_subsystem(self, name: str) -> int:
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT id FROM subsystems WHERE name = ?", (name,))
            row = cur.fetchone()
            if row:
                return row[0]
            cur.execute("INSERT INTO subsystems (name) VALUES (?)", (name,))
            conn.commit()
            return cur.lastrowid

    def list_subsystems(self) -> List[Dict[str, Any]]:
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                SELECT s.id, s.name, s.description, s.subnet_range, s.created_at,
                       COUNT(DISTINCT h.id), COUNT(DISTINCT v.id)
                FROM subsystems s
                LEFT JOIN hosts h ON s.id = h.subsystem_id
                LEFT JOIN vulnerabilities v ON h.id = v.host_id
                GROUP BY s.id
                ORDER BY s.name
                """
            )
            keys = ("id", "name", "description", "subnet_range", "created_at",
                    "host_count", "vuln_count")
            return [dict(zip(keys, row)) for row in cur.fetchall()]

    # ------------------------------------------------------------------
    # Host management
    # ------------------------------------------------------------------
    def _get_or_create_host(self, ip_address: str, subsystem_id: Optional[int] = None,
                            hostname: Optional[str] = None,
                            os_fingerprint: Optional[str] = None) -> int:
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            # `IS ?` gives NULL-safe equality in SQLite.
            cur.execute(
                "SELECT id FROM hosts WHERE ip_address = ? AND subsystem_id IS ?",
                (ip_address, subsystem_id),
            )
            row = cur.fetchone()
            if row:
                cur.execute("UPDATE hosts SET last_seen = CURRENT_TIMESTAMP WHERE id = ?",
                            (row[0],))
                conn.commit()
                return row[0]
            cur.execute(
                "INSERT INTO hosts (ip_address, subsystem_id, hostname, os_fingerprint) "
                "VALUES (?, ?, ?, ?)",
                (ip_address, subsystem_id, hostname, os_fingerprint),
            )
            conn.commit()
            return cur.lastrowid

    # ------------------------------------------------------------------
    # Vulnerability storage
    # ------------------------------------------------------------------
    def store_vulnerability(self, host_ip: str, vuln_type: str, severity: str,
                            title: str, subsystem: Optional[str] = None,
                            **details) -> int:
        if severity not in self.SEVERITY_LEVELS:
            raise ValueError(
                f"Invalid severity: {severity}. Must be one of {self.SEVERITY_LEVELS}"
            )
        if vuln_type not in self.VULN_TYPES:
            logger.warning("Unknown vulnerability type: %s", vuln_type)

        subsystem_id = self.get_or_create_subsystem(subsystem) if subsystem else None
        host_id = self._get_or_create_host(
            host_ip,
            subsystem_id,
            details.get("hostname"),
            details.get("os_fingerprint"),
        )

        with self.db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO vulnerabilities
                    (host_id, vulnerability_type, severity, title, description,
                     affected_component, proof_of_concept, cvss_score, cwe_id,
                     cve_id, discovered_by_skill)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    host_id, vuln_type, severity, title,
                    details.get("description"),
                    details.get("affected_component"),
                    details.get("proof_of_concept"),
                    details.get("cvss_score"),
                    details.get("cwe_id"),
                    details.get("cve_id"),
                    details.get("discovered_by_skill", "manual"),
                ),
            )
            vuln_id = cur.lastrowid

            if details.get("url"):
                headers = details.get("request_headers")
                cur.execute(
                    """
                    INSERT INTO web_findings
                        (vulnerability_id, url, parameter, http_method, payload,
                         response_evidence, context, request_headers)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        vuln_id, details.get("url"), details.get("parameter"),
                        details.get("http_method"), details.get("payload"),
                        details.get("response_evidence"), details.get("context"),
                        json.dumps(headers) if headers else None,
                    ),
                )
            conn.commit()

        logger.info("Stored %s %s vuln '%s' (ID: %s)", severity, vuln_type, title, vuln_id)
        return vuln_id

    def store_sqli_vulnerability(self, host_ip: str, url: str, parameter: str,
                                 payload: str, subsystem: Optional[str] = None,
                                 **details) -> int:
        details.setdefault("title", f"SQL Injection in {parameter}")
        details.setdefault("description",
                           f"SQL injection vulnerability in parameter {parameter}")
        details.setdefault("cwe_id", "CWE-89")
        details.setdefault("discovered_by_skill", "exploit-sqli")
        return self.store_vulnerability(
            host_ip=host_ip,
            vuln_type="sqli",
            severity=details.pop("severity", "High"),
            subsystem=subsystem,
            url=url,
            parameter=parameter,
            payload=payload,
            http_method=details.pop("http_method", "GET"),
            **details,
        )

    def store_xss_vulnerability(self, host_ip: str, url: str, xss_type: str,
                                payload: str, subsystem: Optional[str] = None,
                                **details) -> int:
        details.setdefault("title", f"{xss_type.capitalize()} XSS")
        details.setdefault("description",
                           f"{xss_type} cross-site scripting vulnerability")
        details.setdefault("cwe_id", "CWE-79")
        details.setdefault("discovered_by_skill", "exploit-xss")
        return self.store_vulnerability(
            host_ip=host_ip,
            vuln_type="xss",
            severity=details.pop("severity", "Medium"),
            subsystem=subsystem,
            url=url,
            payload=payload,
            context=details.pop("context", "html_body"),
            **details,
        )

    def store_lfi_vulnerability(self, host_ip: str, url: str, payload: str,
                                file_read: str = "", subsystem: Optional[str] = None,
                                **details) -> int:
        details.setdefault("title", "Local File Inclusion")
        details.setdefault("description",
                           "Local file inclusion vulnerability allows reading "
                           "files from the server")
        details.setdefault("cwe_id", "CWE-98")
        details.setdefault("discovered_by_skill", "exploit-lfi")
        details.setdefault("proof_of_concept", file_read or payload)
        return self.store_vulnerability(
            host_ip=host_ip,
            vuln_type="lfi",
            severity=details.pop("severity", "High"),
            subsystem=subsystem,
            url=url,
            payload=payload,
            response_evidence=file_read,
            **details,
        )

    # ------------------------------------------------------------------
    # Port scan storage
    # ------------------------------------------------------------------
    def store_port_scan(self, host_ip: str, ports: List[Dict[str, Any]],
                        scan_tool: str = "nmap",
                        subsystem: Optional[str] = None) -> None:
        if not ports:
            logger.warning("No ports to store for %s", host_ip)
            return
        subsystem_id = self.get_or_create_subsystem(subsystem) if subsystem else None
        host_id = self._get_or_create_host(host_ip, subsystem_id)

        stored = 0
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            for p in ports:
                try:
                    cur.execute(
                        """
                        INSERT OR REPLACE INTO port_scan_results
                            (host_id, port, protocol, state, service, version,
                             product, extra_info, scan_tool)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            host_id, p.get("port"), p.get("protocol", "tcp"),
                            p.get("state", "open"), p.get("service"),
                            p.get("version"), p.get("product"),
                            p.get("extra_info"), scan_tool,
                        ),
                    )
                    stored += 1
                except sqlite3.Error as exc:
                    logger.error("Failed to store port %s: %s", p, exc)
            conn.commit()
        logger.info("Stored %s ports for %s (tool: %s)", stored, host_ip, scan_tool)

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------
    def get_vulnerabilities(self, subsystem: Optional[str] = None,
                            severity: Optional[str] = None,
                            vuln_type: Any = None,
                            host_ip: Optional[str] = None) -> List[Dict[str, Any]]:
        with self.db.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            query = """
                SELECT v.id, v.vulnerability_type, v.severity, v.title,
                       v.description, v.affected_component, v.proof_of_concept,
                       v.cvss_score, v.cwe_id, v.cve_id, v.status,
                       v.discovered_at, v.discovered_by_skill,
                       h.ip_address AS host_ip, h.hostname, h.os_fingerprint,
                       s.name AS subsystem_name,
                       wf.url, wf.parameter, wf.http_method, wf.payload,
                       wf.response_evidence, wf.context, wf.request_headers
                FROM vulnerabilities v
                JOIN hosts h ON v.host_id = h.id
                LEFT JOIN subsystems s ON h.subsystem_id = s.id
                LEFT JOIN web_findings wf ON v.id = wf.vulnerability_id
                WHERE 1=1
            """
            params: List[Any] = []
            if subsystem:
                query += " AND s.name = ?"
                params.append(subsystem)
            if severity:
                query += " AND v.severity = ?"
                params.append(severity)
            if vuln_type:
                if isinstance(vuln_type, (list, tuple, set)):
                    values = list(vuln_type)
                    query += f" AND v.vulnerability_type IN ({','.join('?' * len(values))})"
                    params.extend(values)
                else:
                    query += " AND v.vulnerability_type = ?"
                    params.append(vuln_type)
            if host_ip:
                query += " AND h.ip_address = ?"
                params.append(host_ip)
            query += " ORDER BY v.cvss_score DESC, v.discovered_at DESC"
            cur.execute(query, params)
            rows = [dict(r) for r in cur.fetchall()]

        for row in rows:
            if row.get("request_headers"):
                try:
                    row["request_headers"] = json.loads(row["request_headers"])
                except (TypeError, ValueError):
                    pass
        return rows

    def get_host_summary(self, host_ip: str,
                         subsystem: Optional[str] = None) -> Optional[Dict[str, Any]]:
        with self.db.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            subsystem_id = None
            if subsystem:
                cur.execute("SELECT id FROM subsystems WHERE name = ?", (subsystem,))
                row = cur.fetchone()
                if row:
                    subsystem_id = row[0]
            cur.execute(
                "SELECT h.*, s.name AS subsystem_name FROM hosts h "
                "LEFT JOIN subsystems s ON h.subsystem_id = s.id "
                "WHERE h.ip_address = ?"
                + (" AND h.subsystem_id IS ?" if subsystem else " ORDER BY h.id"),
                (host_ip, subsystem_id) if subsystem else (host_ip,),
            )
            host = cur.fetchone()
            if not host:
                return None

            summary = dict(host)
            cur.execute(
                "SELECT port, protocol, state, service, version, product, "
                "extra_info, scan_tool FROM port_scan_results "
                "WHERE host_id = ? ORDER BY port",
                (summary["id"],),
            )
            summary["ports"] = [dict(r) for r in cur.fetchall()]
            cur.execute(
                "SELECT v.id, v.vulnerability_type, v.severity, v.title, "
                "v.description, v.proof_of_concept, v.cvss_score, v.cwe_id, "
                "v.cve_id, v.discovered_at, wf.url, wf.parameter, wf.context "
                "FROM vulnerabilities v LEFT JOIN web_findings wf "
                "ON v.id = wf.vulnerability_id WHERE v.host_id = ? "
                "ORDER BY v.cvss_score DESC",
                (summary["id"],),
            )
            summary["vulnerabilities"] = [dict(r) for r in cur.fetchall()]

        summary["open_ports_count"] = sum(
            1 for p in summary["ports"] if p["state"] == "open"
        )
        summary["vuln_count"] = len(summary["vulnerabilities"])
        breakdown: Dict[str, int] = {}
        for v in summary["vulnerabilities"]:
            breakdown[v["severity"]] = breakdown.get(v["severity"], 0) + 1
        summary["severity_breakdown"] = breakdown
        return summary

    def get_subsystem_statistics(self, subsystem: Optional[str] = None) -> Dict[str, Any]:
        with self.db.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            if subsystem:
                cur.execute("SELECT id FROM subsystems WHERE name = ?", (subsystem,))
                row = cur.fetchone()
                if not row:
                    return {}
                subsystem_id = row[0]
                cur.execute("SELECT COUNT(*) FROM hosts WHERE subsystem_id = ?",
                            (subsystem_id,))
                total_hosts = cur.fetchone()[0]
                cur.execute("SELECT id FROM hosts WHERE subsystem_id = ?",
                            (subsystem_id,))
            else:
                cur.execute("SELECT COUNT(*) FROM hosts")
                total_hosts = cur.fetchone()[0]
                cur.execute("SELECT id FROM hosts")

            host_ids = [r[0] for r in cur.fetchall()]
            if not host_ids:
                return {"subsystem": subsystem or "all", "total_hosts": total_hosts,
                        "total_vulnerabilities": 0, "severity_breakdown": {},
                        "type_breakdown": {}, "average_cvss": None}

            placeholders = ",".join("?" * len(host_ids))
            cur.execute(
                f"""
                SELECT COUNT(*) AS total_vulns,
                       COUNT(CASE WHEN severity = 'Critical' THEN 1 END) AS critical_count,
                       COUNT(CASE WHEN severity = 'High' THEN 1 END) AS high_count,
                       COUNT(CASE WHEN severity = 'Medium' THEN 1 END) AS medium_count,
                       COUNT(CASE WHEN severity = 'Low' THEN 1 END) AS low_count,
                       COUNT(CASE WHEN severity = 'Info' THEN 1 END) AS info_count,
                       AVG(cvss_score) AS avg_cvss
                FROM vulnerabilities WHERE host_id IN ({placeholders})
                """,
                host_ids,
            )
            stats = cur.fetchone()
            cur.execute(
                f"SELECT vulnerability_type, COUNT(*) AS c FROM vulnerabilities "
                f"WHERE host_id IN ({placeholders}) GROUP BY vulnerability_type "
                f"ORDER BY c DESC",
                host_ids,
            )
            type_breakdown = {r["vulnerability_type"]: r["c"] for r in cur.fetchall()}

        return {
            "subsystem": subsystem or "all",
            "total_hosts": total_hosts,
            "total_vulnerabilities": stats["total_vulns"],
            "severity_breakdown": {
                "Critical": stats["critical_count"],
                "High": stats["high_count"],
                "Medium": stats["medium_count"],
                "Low": stats["low_count"],
                "Info": stats["info_count"],
            },
            "type_breakdown": type_breakdown,
            "average_cvss": round(stats["avg_cvss"], 1) if stats["avg_cvss"] else None,
        }

    # ------------------------------------------------------------------
    def close(self) -> None:
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
