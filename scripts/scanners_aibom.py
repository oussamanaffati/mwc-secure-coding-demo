"""Adapter for Cisco AI BOM's deterministic MCP detector, not `analyze`."""
import json
from pathlib import Path

from aibom.models.scan import ScanContext
from aibom.scanners.mcp_detector import McpDetector


def main():
    source = Path('orbit_esim_mcp.py')
    if not source.is_file():
        raise FileNotFoundError(source)
    detector = McpDetector()
    components, _ = detector.scan(ScanContext(paths=[str(source)]))
    print(json.dumps({
        'mode': 'deterministic_detector_only',
        'detector': detector.name,
        'synthetic_fixture': True,
        'components': [{
            'name': c.name,
            'type': c.component_type.value,
            'file': Path(c.file_path).name,
            'line': c.line_number,
            'detection_source': c.detection_source.value,
        } for c in components],
    }, indent=2))


if __name__ == '__main__':
    main()
