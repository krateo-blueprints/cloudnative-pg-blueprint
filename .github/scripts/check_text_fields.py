#!/usr/bin/env python3
"""Order the chart with text the upstream chart can't take, and with text it can. Only the first must be refused, and for its text.

    python3 -I .github/scripts/check_text_fields.py helm/cloudnative-pg     (after helm dependency update)
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

LINES = ["a\nb", "a\rb", "a\u0085b", "a\u2028b", "a\u2029b", "a\u007fb"]
REASONS = ("does not match pattern", "a text field ", "the name of a label ")
KEY = "cloudnative-pg/"
BASE = {"cloudnative-pg": {"crds": {"create": False}, "monitoring": {"grafanaDashboard": {"create": True}, "podMonitorEnabled": True}}}
# Texts, inside a list, and as a name.
FIELDS = [
    "image/repository", "image/tag", "image/pullPolicy", "nameOverride", "fullnameOverride", "namespaceOverride", "dnsPolicy", "priorityClassName", "config/name",
    "additionalArgs[]", "service/name", "service/type", "service/ipFamilyPolicy", "serviceAccount/name", "webhook/mutating/failurePolicy", "monitoringQueriesConfigMap/name",
    "monitoring/grafanaDashboard/namespace", "monitoring/grafanaDashboard/configMapName", "monitoring/grafanaDashboard/sidecarLabel", "podAnnotations{}", "commonAnnotations{}",
]
REFUSED = [
    ("additionalEnv", [{"name": "A", "value": '{{ fail "x" }}'}]), ("additionalEnv", [{"name": "A", "value": "{{ .Values.config.name }}"}]),
    ("additionalVolumes", [{"name": "{{ `a` }}"}]), ("additionalVolumeMounts", [{"name": "a", "mountPath": "{{- .Release.Name }}"}]),
    ("monitoring/podMonitorTLSConfig", {"{{ .Release.Time }}": "a"}), ("additionalArgs[]", '"a'), ("additionalArgs[]", "a: b"), ("dnsPolicy", "[a"), ("dnsPolicy", "|"),
    ("image/repository", 'a" #'), ("fullnameOverride", "'a'"), ("monitoring/grafanaDashboard/sidecarLabel", "a: b #"), ("config/data", {"WATCH_NAMESPACE": "a,b\nc"}),
]
ACCEPTED = [
    ("additionalArgs", ["--log-level=debug", '"--a=b: c"', "--x={}"]), ("additionalEnv", [{"name": "RELEASE_NAME", "value": "{{ .Release.Name }}"}, {"name": "B", "value": "two\nlines"}]),
    ("additionalEnv", [{"name": "A", "value": "{{ `{{ .x }}` }}"}]), ("additionalVolumes", [{"name": "a", "emptyDir": {}}]),
    ("additionalVolumeMounts", [{"name": "a", "mountPath": "/{{ .Release.Namespace }}"}]), ("monitoring/podMonitorTLSConfig", {"ca": {"secret": {"name": "a", "key": "ca.crt"}}}),
    ("config/data", {"INHERITED_LABELS": "a, b", "NOTE": "two\nlines", "WATCH_NAMESPACE": "a, b\n"}), ("podAnnotations", {"note": "two\nlines"}),
    ("monitoringQueriesConfigMap/queries", "a:\n  query: |\n    SELECT '{{ x }}'\n"), ("image/tag", ""), ("image/tag", "1.31.0@sha256:12"), ("dnsPolicy", ""),
    ("affinity", {"nodeAffinity": {}}), ("imagePullSecrets", [{"name": "registry"}]), ("nodeSelector", {"kubernetes.io/os": "linux"}), ("replicaCount", 2),
    ("monitoring/grafanaDashboard/sidecarLabel", "example.com/grafana_dashboard"), ("monitoring/grafanaDashboard/sidecarLabelValue", "a: b"),
]


def order(chart, path, value):
    if path.endswith("[]"):
        path, value = path[:-2], [value]
    elif path.endswith("{}"):
        path, value = path[:-2], {value: "1"}
    values = json.loads(json.dumps(BASE))
    at = values
    *parents, last = (KEY + path).split("/")
    for key in parents:
        at = at.setdefault(key, {})
    at[last] = value
    return subprocess.run(["helm", "template", "demo", chart, "-n", "demo", "-f", "-"], input=json.dumps(values), capture_output=True, text=True)


def main(chart):
    refused = [(path, text) for path in FIELDS for text in LINES] + REFUSED
    with ThreadPoolExecutor(4) as pool:
        bad = list(pool.map(lambda x: order(chart, *x), refused))
        good = list(pool.map(lambda x: order(chart, *x), ACCEPTED))
    wrong = [f"{path} = {ascii(value)} must be refused for its text: {got.stderr[:300]}" for (path, value), got in zip(refused, bad)
             if not got.returncode or not any(reason in got.stderr for reason in REASONS)]
    wrong += [f"{path} = {ascii(value)} must work: {got.stderr[:300]}" for (path, value), got in zip(ACCEPTED, good) if got.returncode]
    print("\n".join(wrong + [f"{chart}: {len(refused)} refused and {len(ACCEPTED)} accepted orders, {len(wrong)} wrong"]))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
