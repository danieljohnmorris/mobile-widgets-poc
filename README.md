# Omarchy Mobile POC Widget Store

A minimal static `format: 1` widget store repository for testing multi-marketplace widget stores in Omarchy Mobile (`omarchy-mobile-widget-store`).

## Included widgets

- `omarchy/phone-vitals` (`2x2`) — Compact phone clock and day progress glance.
- `omarchy/world-pulse` (`4x1`) — Wide local time + ISO date strip.
- `alice/calendar` (`3x3`) — Intentional `author/name` collision fixture for verifying cross-store namespace isolation.

## Rebuild `index.json`

```bash
python3 build_index.py
```

## Host on GitHub Pages

1. Push this repo to GitHub and enable GitHub Pages from the `main` branch (root).
2. Add it on Omarchy Mobile via the **Widgets → Stores** sheet or CLI:

```bash
omarchy-mobile-widget-store add-store <owner>/mobile-widgets-poc
```
