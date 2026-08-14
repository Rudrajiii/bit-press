import json
import os
from visualizer.exporter import HuffmanTreeExporter
from src.tree import HuffmanNode

class HuffmanTreeRenderer:
    """
    Renders Huffman Tree into an interactive visual web document with responsive SVG canvas.
    Includes Decompression Path Tracing, Edge Highlighting, and ChatGPT-style Progressive Text Streaming.
    """
    def __init__(self):
        self.exporter = HuffmanTreeExporter()

    def generate_html(self, root: HuffmanNode | None, file_title: str = "Huffman Tree Visualization", bit_stream: str = "", sample_text: str = "") -> str:
        data = self.exporter.export_tree_data(root, bit_stream=bit_stream, sample_text=sample_text)
        json_payload = json.dumps(data)

        html_template = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{file_title} - Huffman Tree Visualizer</title>
            <link rel="preconnect" href="https://fonts.googleapis.com">
            <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
            <style>
                :root {{
                    --bg-dark: #17171a;
                    --bg-canvas: #121215;
                    --panel-bg: #1c1c20;
                    --panel-border: #27272a;
                    --card-bg: #232328;
                    --card-border: #2e2e34;
                    --text-main: #ececee;
                    --text-muted: #9f9ea8;
                    --accent-terracotta: #da7756;
                    --accent-ochre: #d97706;
                    --accent-blue: #60a5fa;
                    --accent-green: #4ade80;
                    --node-leaf-bg: #222227;
                    --node-leaf-border: #da7756;
                    --node-internal-bg: #1a1a1f;
                    --node-internal-border: #33333a;
                    --edge-line: #3f3f46;
                }}

                * {{
                    box-sizing: border-box;
                    margin: 0;
                    padding: 0;
                }}

                body {{
                    font-family: 'Inter', system-ui, -apple-system, sans-serif;
                    background-color: var(--bg-dark);
                    color: var(--text-main);
                    height: 100vh;
                    overflow: hidden;
                    display: flex;
                    flex-direction: column;
                }}

                /* Header Bar */
                header {{
                    height: 56px;
                    background: var(--panel-bg);
                    border-bottom: 1px solid var(--panel-border);
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    padding: 0 20px;
                    z-index: 20;
                }}

                .brand {{
                    display: flex;
                    align-items: center;
                    gap: 12px;
                }}

                .brand-icon {{
                    width: 28px;
                    height: 28px;
                    background: var(--accent-terracotta);
                    border-radius: 6px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-weight: 700;
                    color: #17171a;
                    font-size: 15px;
                }}

                .brand h1 {{
                    font-size: 16px;
                    font-weight: 600;
                    letter-spacing: -0.01em;
                    color: var(--text-main);
                }}

                .controls-top {{
                    display: flex;
                    align-items: center;
                    gap: 10px;
                }}

                .search-box {{
                    position: relative;
                }}

                .search-box input {{
                    background: #141417;
                    border: 1px solid var(--panel-border);
                    border-radius: 6px;
                    padding: 6px 12px 6px 30px;
                    color: var(--text-main);
                    font-size: 13px;
                    outline: none;
                    width: 200px;
                    transition: border-color 0.15s;
                }}

                .search-box input:focus {{
                    border-color: var(--accent-terracotta);
                }}

                .search-box svg {{
                    position: absolute;
                    left: 9px;
                    top: 50%;
                    transform: translateY(-50%);
                    width: 14px;
                    height: 14px;
                    fill: var(--text-muted);
                }}

                .btn {{
                    background: var(--card-bg);
                    border: 1px solid var(--panel-border);
                    color: var(--text-main);
                    padding: 6px 12px;
                    border-radius: 6px;
                    font-size: 13px;
                    font-weight: 500;
                    cursor: pointer;
                    display: flex;
                    align-items: center;
                    gap: 6px;
                    transition: background 0.15s, border-color 0.15s;
                }}

                .btn:hover {{
                    background: #2a2a30;
                    border-color: #3f3f46;
                }}

                .btn-primary {{
                    background: var(--accent-terracotta);
                    border: 1px solid var(--accent-terracotta);
                    color: #17171a;
                    font-weight: 600;
                }}

                .btn-primary:hover {{
                    background: #e07a5f;
                    border-color: #e07a5f;
                }}

                .btn-accent {{
                    background: var(--accent-blue);
                    border: 1px solid var(--accent-blue);
                    color: #17171a;
                    font-weight: 600;
                }}

                .btn-accent:hover {{
                    background: #93c5fd;
                }}

                /* Main Workspace Layout */
                .workspace {{
                    flex: 1;
                    display: flex;
                    position: relative;
                    overflow: hidden;
                }}

                /* SVG Canvas Container */
                #canvas-container {{
                    flex: 1;
                    background-color: var(--bg-canvas);
                    background-image: radial-gradient(#27272a 1px, transparent 1px);
                    background-size: 24px 24px;
                    cursor: grab;
                    position: relative;
                    overflow: hidden;
                }}

                #canvas-container:active {{
                    cursor: grabbing;
                }}

                svg#tree-svg {{
                    width: 100%;
                    height: 100%;
                    transform-origin: 0 0;
                }}

                /* Zoom Controls Floating Panel */
                .zoom-controls {{
                    position: absolute;
                    bottom: 20px;
                    left: 20px;
                    background: var(--panel-bg);
                    border: 1px solid var(--panel-border);
                    border-radius: 8px;
                    display: flex;
                    flex-direction: column;
                    gap: 2px;
                    padding: 3px;
                    z-index: 10;
                }}

                .zoom-btn {{
                    width: 30px;
                    height: 30px;
                    border-radius: 5px;
                    border: none;
                    background: transparent;
                    color: var(--text-main);
                    font-size: 15px;
                    cursor: pointer;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                }}

                .zoom-btn:hover {{
                    background: #28282e;
                }}

                /* Decompression Simulation Dock */
                .sim-dock {{
                    position: absolute;
                    bottom: 20px;
                    left: 50%;
                    transform: translateX(-50%);
                    background: var(--panel-bg);
                    border: 1px solid var(--panel-border);
                    border-radius: 10px;
                    padding: 10px 16px;
                    display: flex;
                    flex-direction: column;
                    gap: 8px;
                    z-index: 12;
                    min-width: 480px;
                }}

                .sim-controls-row {{
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    gap: 12px;
                }}

                .sim-btn-group {{
                    display: flex;
                    align-items: center;
                    gap: 6px;
                }}

                .sim-speed-select {{
                    background: #141417;
                    border: 1px solid var(--panel-border);
                    color: var(--text-main);
                    border-radius: 6px;
                    padding: 4px 8px;
                    font-size: 12px;
                    outline: none;
                    cursor: pointer;
                }}

                /* Bit Stream Ticker Bar */
                .bit-ticker-container {{
                    display: flex;
                    align-items: center;
                    gap: 8px;
                    background: #141417;
                    border: 1px solid var(--card-border);
                    border-radius: 6px;
                    padding: 6px 10px;
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 13px;
                    overflow: hidden;
                }}

                .bit-ticker-label {{
                    font-size: 10px;
                    color: var(--text-muted);
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                    white-space: nowrap;
                }}

                .bit-window {{
                    display: flex;
                    align-items: center;
                    gap: 4px;
                    overflow: hidden;
                    flex: 1;
                    justify-content: center;
                }}

                .bit-cell {{
                    width: 22px;
                    height: 24px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    border-radius: 4px;
                    background: #1c1c20;
                    color: var(--text-muted);
                    font-size: 12px;
                    font-weight: 600;
                }}

                .bit-cell.active-bit-0 {{
                    background: var(--accent-blue);
                    color: #17171a;
                    font-weight: 700;
                    transform: scale(1.15);
                }}

                .bit-cell.active-bit-1 {{
                    background: var(--accent-terracotta);
                    color: #17171a;
                    font-weight: 700;
                    transform: scale(1.15);
                }}

                .progress-bar-container {{
                    width: 100%;
                    height: 4px;
                    background: #27272a;
                    border-radius: 2px;
                    overflow: hidden;
                }}

                .progress-bar-fill {{
                    height: 100%;
                    width: 0%;
                    background: var(--accent-terracotta);
                    transition: width 0.1s linear;
                }}

                /* Side Drawer Summary Panel */
                aside.sidebar {{
                    width: 360px;
                    background: var(--panel-bg);
                    border-left: 1px solid var(--panel-border);
                    display: flex;
                    flex-direction: column;
                    z-index: 15;
                    overflow: hidden;
                }}

                .sidebar-header {{
                    padding: 14px 18px;
                    border-bottom: 1px solid var(--panel-border);
                }}

                .sidebar-header h2 {{
                    font-size: 14px;
                    font-weight: 600;
                    color: var(--text-main);
                }}

                .stats-grid {{
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 8px;
                    padding: 12px 16px;
                    border-bottom: 1px solid var(--panel-border);
                }}

                .stat-card {{
                    background: var(--card-bg);
                    border: 1px solid var(--card-border);
                    padding: 8px 10px;
                    border-radius: 6px;
                    min-width: 0;
                }}

                .stat-value {{
                    font-size: 14px;
                    font-weight: 600;
                    color: var(--accent-terracotta);
                    font-family: 'JetBrains Mono', monospace;
                    white-space: nowrap;
                    overflow: hidden;
                    text-overflow: ellipsis;
                }}

                .stat-label {{
                    font-size: 10px;
                    color: var(--text-muted);
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                    margin-top: 2px;
                }}

                /* Progressive Text Terminal Section inside Sidebar */
                .terminal-sidebar-section {{
                    background: #141417;
                    border-bottom: 1px solid var(--panel-border);
                    display: flex;
                    flex-direction: column;
                    max-height: 180px;
                    min-height: 140px;
                }}

                .terminal-header {{
                    background: #19191d;
                    padding: 8px 14px;
                    border-bottom: 1px solid var(--panel-border);
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                }}

                .terminal-header h3 {{
                    font-size: 11px;
                    font-weight: 600;
                    color: var(--accent-terracotta);
                    display: flex;
                    align-items: center;
                    gap: 6px;
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                }}

                .terminal-body {{
                    padding: 10px 12px;
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 12px;
                    color: var(--text-main);
                    overflow-y: auto;
                    flex: 1;
                    white-space: pre-wrap;
                    word-break: break-word;
                    line-height: 1.5;
                    text-align: left;
                }}


                .blinking-cursor {{
                    display: inline-block;
                    width: 7px;
                    height: 13px;
                    background: var(--accent-terracotta);
                    margin-left: 2px;
                    vertical-align: baseline;
                    animation: blink 0.8s infinite;
                }}

                @keyframes blink {{
                    0%, 100% {{ opacity: 1; }}
                    50% {{ opacity: 0; }}
                }}


                .table-container {{
                    flex: 1;
                    overflow-y: auto;
                    padding: 12px 16px;
                }}

                .table-title {{
                    font-size: 11px;
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                    color: var(--text-muted);
                    margin-bottom: 8px;
                    font-weight: 600;
                }}

                table.codes-table {{
                    width: 100%;
                    border-collapse: collapse;
                    font-size: 12px;
                }}

                table.codes-table th {{
                    text-align: left;
                    padding: 6px 4px;
                    color: var(--text-muted);
                    font-weight: 500;
                    border-bottom: 1px solid var(--panel-border);
                }}

                table.codes-table td {{
                    padding: 6px 4px;
                    border-bottom: 1px solid #222227;
                }}

                .code-badge {{
                    font-family: 'JetBrains Mono', monospace;
                    background: #24242a;
                    border: 1px solid #33333a;
                    color: var(--accent-blue);
                    padding: 2px 6px;
                    border-radius: 4px;
                    font-size: 11px;
                    letter-spacing: 0.5px;
                    display: inline-block;
                }}

                .char-tag {{
                    font-family: 'JetBrains Mono', monospace;
                    font-weight: 600;
                    color: var(--accent-terracotta);
                }}

                /* SVG Edge & Path Animations */
                .edge-path {{
                    fill: none;
                    stroke: var(--edge-line);
                    stroke-width: 1.8px;
                    transition: stroke 0.04s, stroke-width 0.04s;
                }}

                body.fast-sim .edge-path,
                body.fast-sim .edge-label-group circle,
                body.fast-sim .tree-node rect {{
                    transition: none !important;
                }}

                .edge-path.active-edge-0 {{
                    stroke: var(--accent-blue) !important;
                    stroke-width: 3.5px !important;
                }}

                .edge-path.active-edge-1 {{
                    stroke: var(--accent-terracotta) !important;
                    stroke-width: 3.5px !important;
                }}

                .edge-label-group circle {{
                    fill: #17171a;
                    stroke-width: 1.5px;
                    transition: r 0.04s, fill 0.04s;
                }}


                .edge-label-group.left circle {{
                    stroke: var(--accent-blue);
                }}

                .edge-label-group.right circle {{
                    stroke: var(--accent-terracotta);
                }}

                .edge-label-group.active-label-0 circle {{
                    fill: var(--accent-blue) !important;
                    r: 12px !important;
                }}

                .edge-label-group.active-label-1 circle {{
                    fill: var(--accent-terracotta) !important;
                    r: 12px !important;
                }}

                .edge-label-group.active-label-0 .edge-label-text,
                .edge-label-group.active-label-1 .edge-label-text {{
                    fill: #17171a !important;
                    font-weight: 800 !important;
                }}

                .edge-label-text {{
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 10px;
                    font-weight: 600;
                    dominant-baseline: central;
                    text-anchor: middle;
                }}

                .edge-label-group.left .edge-label-text {{
                    fill: var(--accent-blue);
                }}

                .edge-label-group.right .edge-label-text {{
                    fill: var(--accent-terracotta);
                }}

                /* Node Visual Objects */
                .tree-node {{
                    cursor: pointer;
                    transition: transform 0.2s;
                }}

                .node-internal rect {{
                    fill: var(--node-internal-bg);
                    stroke: var(--node-internal-border);
                    stroke-width: 1.5px;
                    rx: 18px;
                    transition: stroke 0.15s, stroke-width 0.15s;
                }}

                .node-leaf rect {{
                    fill: var(--node-leaf-bg);
                    stroke: var(--node-leaf-border);
                    stroke-width: 1.5px;
                    rx: 8px;
                    transition: stroke 0.15s, fill 0.15s, stroke-width 0.15s;
                }}

                .node-highlight rect {{
                    stroke: #f43f5e !important;
                    stroke-width: 2.5px !important;
                }}

                /* Active Path Traversal Pulsing Node */
                .node-active-trace rect {{
                    stroke: var(--accent-terracotta) !important;
                    stroke-width: 3px !important;
                    fill: #2c2522 !important;
                }}

                /* Leaf Flash when Character Decoded */
                .leaf-flash rect {{
                    stroke: var(--accent-green) !important;
                    fill: #1d3323 !important;
                    stroke-width: 3px !important;
                }}

                .node-freq {{
                    font-family: 'Inter', sans-serif;
                    font-size: 12px;
                    font-weight: 600;
                    fill: var(--text-muted);
                    text-anchor: middle;
                    dominant-baseline: central;
                }}

                .node-char {{
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 13px;
                    font-weight: 600;
                    fill: var(--text-main);
                    text-anchor: middle;
                    dominant-baseline: central;
                }}

                .node-code {{
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 11px;
                    font-weight: 500;
                    fill: var(--accent-terracotta);
                    text-anchor: middle;
                    dominant-baseline: central;
                }}

                /* Tooltip */
                #tooltip {{
                    position: absolute;
                    display: none;
                    background: #1c1c20;
                    border: 1px solid var(--panel-border);
                    border-radius: 6px;
                    padding: 8px 12px;
                    font-size: 12px;
                    color: var(--text-main);
                    pointer-events: none;
                    z-index: 100;
                    line-height: 1.5;
                }}
            </style>
        </head>
        <body>
            <header>
                <div class="brand">
                    <div class="brand-icon">H</div>
                    <h1>Huffman Tree Visualizer <span style="font-size: 13px; color: var(--text-muted); font-weight: 400;">({file_title})</span></h1>
                </div>
                <div class="controls-top">
                    <div class="search-box">
                        <svg viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
                        <input type="text" id="search-input" placeholder="Search char (e.g. 'a' or 'Space')..." oninput="searchTree(this.value)">
                    </div>
                    <button class="btn btn-accent" id="btn-toggle-sim" onclick="toggleSimPanel()">Decompress Tracing ▶</button>
                    <button class="btn btn-primary" onclick="resetZoom()">Reset View</button>
                    <button class="btn" onclick="exportSVG()">Download SVG</button>
                </div>
            </header>

            <div class="workspace">
                <div id="canvas-container">
                    <div id="tooltip"></div>
                    <div class="zoom-controls">
                        <button class="zoom-btn" onclick="zoomCanvas(1.2)" title="Zoom In">+</button>
                        <button class="zoom-btn" onclick="zoomCanvas(0.8)" title="Zoom Out">-</button>
                        <button class="zoom-btn" onclick="resetZoom()" title="Reset View">&#215;</button>
                    </div>

                    <!-- Decompression Simulation Floating Dock -->
                    <div class="sim-dock" id="sim-dock">
                        <div class="sim-controls-row">
                            <div class="sim-btn-group">
                                <button class="btn btn-primary" id="btn-play-pause" onclick="simulator.togglePlay()">▶ Play</button>
                                <button class="btn" onclick="simulator.stepForward()">⏭ Step</button>
                                <button class="btn" onclick="simulator.reset()">↺ Reset</button>
                            </div>
                            <div style="display: flex; align-items: center; gap: 8px;">
                                <span style="font-size: 11px; color: var(--text-muted);">Speed:</span>
                                <select class="sim-speed-select" id="sim-speed" onchange="simulator.setSpeed(this.value)">
                                    <option value="500">1x (Slow)</option>
                                    <option value="250" selected>2x (Normal)</option>
                                    <option value="100">5x (Fast)</option>
                                    <option value="20">10x (Ultra)</option>
                                    <option value="0">Instant</option>
                                </select>
                            </div>
                        </div>

                        <div class="bit-ticker-container">
                            <span class="bit-ticker-label">Bit Stream:</span>
                            <div class="bit-window" id="bit-window"></div>
                            <span style="font-size: 11px; color: var(--accent-terracotta); font-family: 'JetBrains Mono';" id="bit-progress-text">0 / 0</span>
                        </div>

                        <div class="progress-bar-container">
                            <div class="progress-bar-fill" id="progress-bar-fill"></div>
                        </div>
                    </div>

                    <svg id="tree-svg">
                        <g id="viewport">
                            <g id="edges-layer"></g>
                            <g id="nodes-layer"></g>
                        </g>
                    </svg>
                </div>

                <aside class="sidebar">
                    <div class="sidebar-header">
                        <h2>Tree Statistics</h2>
                    </div>
                    <div class="stats-grid">
                        <div class="stat-card" title="Total Leaf Nodes">
                            <div class="stat-value" id="stat-leaves">0</div>
                            <div class="stat-label">Leaves</div>
                        </div>
                        <div class="stat-card" title="Tree Height">
                            <div class="stat-value" id="stat-depth">0</div>
                            <div class="stat-label">Max Depth</div>
                        </div>
                        <div class="stat-card" title="Total Nodes">
                            <div class="stat-value" id="stat-nodes">0</div>
                            <div class="stat-label">Total Nodes</div>
                        </div>
                        <div class="stat-card" title="Total Character Frequency">
                            <div class="stat-value" id="stat-freq">0</div>
                            <div class="stat-label">Total Freq</div>
                        </div>
                    </div>

                    <!-- Progressive Text Terminal Section inside Sidebar -->
                    <div class="terminal-sidebar-section">
                        <div class="terminal-header">
                            <h3>DECOMPRESSED OUTPUT STREAM</h3>
                            <span style="font-size: 10px; color: var(--text-muted);" id="stream-count-stats">0 chars</span>
                        </div>
                        <div class="terminal-body" id="terminal-body"><span id="stream-text"></span><span class="blinking-cursor"></span></div>

                    </div>

                    <div class="table-container">
                        <div class="table-title">Huffman Bit Codes</div>
                        <table class="codes-table">
                            <thead>
                                <tr>
                                    <th>Char</th>
                                    <th>Freq</th>
                                    <th>Bit Code</th>
                                </tr>
                            </thead>
                            <tbody id="codes-tbody"></tbody>
                        </table>
                    </div>
                </aside>
            </div>

            <script>
                const treeData = {json_payload};

                // Compact Number Formatting Helper
                function formatCompactNumber(num) {{
                    if (num === null || num === undefined) return '0';
                    if (num >= 1000000000) return (num / 1000000000).toFixed(1).replace(/\\.0$/, '') + 'B';
                    if (num >= 1000000) return (num / 1000000).toFixed(1).replace(/\\.0$/, '') + 'M';
                    if (num >= 100000) return (num / 1000).toFixed(0) + 'k';
                    return num.toLocaleString();
                }}

                // Spacious Layout Parameters for Clean Visual Separation
                const LEVEL_HEIGHT = 120;
                const MIN_NODE_GAP = 32;

                let transform = {{ x: 60, y: 80, scale: 1 }};
                let isDragging = false;
                let startPan = {{ x: 0, y: 0 }};

                const svg = document.getElementById('tree-svg');
                const viewport = document.getElementById('viewport');
                const edgesLayer = document.getElementById('edges-layer');
                const nodesLayer = document.getElementById('nodes-layer');
                const tooltip = document.getElementById('tooltip');

                const nodeMap = new Map();
                const edgeMap = new Map();

                function init() {{
                    if (!treeData.tree) {{
                        nodesLayer.innerHTML = '<text x="100" y="100" fill="#9f9ea8">Empty Tree</text>';
                        return;
                    }}

                    populateStats(treeData);
                    populateCodeTable(treeData.leaves);

                    // Compute Spacious Collision-Free Layout
                    layoutTree(treeData.tree);
                    renderTree(treeData.tree);
                    applyTransform();
                    centerTree();

                    // Initialize Simulator
                    simulator.init(treeData.tree, treeData.bit_stream || generateFallbackBitstream(treeData.leaves));
                }}

                function generateFallbackBitstream(leaves) {{
                    let str = '';
                    for (let i = 0; i < Math.min(leaves.length, 30); i++) {{
                        str += leaves[i].code;
                    }}
                    return str || '0101101001101';
                }}

                // Collision-Free Hierarchical Tree Layout Algorithm
                function layoutTree(root) {{
                    measureNodeDimensions(root);

                    function computeSubtree(node, depth = 0) {{
                        if (!node) return;

                        node.depth = depth;
                        node.y = depth * LEVEL_HEIGHT + 50;

                        if (node.is_leaf && !node.left && !node.right) {{
                            node.relX = 0;
                            const halfW = node.cardWidth / 2;
                            node.contours = [{{ left: -halfW, right: halfW }}];
                            return;
                        }}

                        if (node.left) computeSubtree(node.left, depth + 1);
                        if (node.right) computeSubtree(node.right, depth + 1);

                        if (node.left && node.right) {{
                            let maxShift = MIN_NODE_GAP;
                            const leftC = node.left.contours;
                            const rightC = node.right.contours;
                            const maxDepth = Math.min(leftC.length, rightC.length);

                            for (let d = 0; d < maxDepth; d++) {{
                                const requiredGap = (leftC[d].right - rightC[d].left) + MIN_NODE_GAP;
                                if (requiredGap > maxShift) {{
                                    maxShift = requiredGap;
                                }}
                            }}

                            const halfShift = maxShift / 2;
                            shiftSubtree(node.left, -halfShift);
                            shiftSubtree(node.right, halfShift);

                            node.relX = 0;

                            const halfW = node.cardWidth / 2;
                            node.contours = [{{ left: -halfW, right: halfW }}];

                            const maxLevels = Math.max(leftC.length, rightC.length);
                            for (let d = 0; d < maxLevels; d++) {{
                                const lc = d < leftC.length ? leftC[d] : null;
                                const rc = d < rightC.length ? rightC[d] : null;

                                if (lc && rc) {{
                                    node.contours.push({{
                                        left: Math.min(lc.left, rc.left),
                                        right: Math.max(lc.right, rc.right)
                                    }});
                                }} else if (lc) {{
                                    node.contours.push({{ left: lc.left, right: lc.right }});
                                }} else if (rc) {{
                                    node.contours.push({{ left: rc.left, right: rc.right }});
                                }}
                            }}
                        }} else if (node.left) {{
                            node.relX = 0;
                            shiftSubtree(node.left, 0);
                            const halfW = node.cardWidth / 2;
                            node.contours = [{{ left: -halfW, right: halfW }}];
                            for (let c of node.left.contours) {{
                                node.contours.push({{ left: c.left, right: c.right }});
                            }}
                        }} else if (node.right) {{
                            node.relX = 0;
                            shiftSubtree(node.right, 0);
                            const halfW = node.cardWidth / 2;
                            node.contours = [{{ left: -halfW, right: halfW }}];
                            for (let c of node.right.contours) {{
                                node.contours.push({{ left: c.left, right: c.right }});
                            }}
                        }}
                    }}


                    function shiftSubtree(node, shift) {{
                        if (!node) return;
                        node.relX += shift;
                        if (node.contours) {{
                            for (let c of node.contours) {{
                                c.left += shift;
                                c.right += shift;
                            }}
                        }}
                    }}

                    function applyAbsoluteX(node, parentX = 0) {{
                        if (!node) return;
                        node.x = parentX + node.relX;
                        if (node.left) applyAbsoluteX(node.left, node.x);
                        if (node.right) applyAbsoluteX(node.right, node.x);
                    }}

                    computeSubtree(root, 0);
                    applyAbsoluteX(root, 0);
                }}

                function measureNodeDimensions(node) {{
                    if (!node) return;

                    const formattedFreq = formatCompactNumber(node.freq);

                    if (node.is_leaf) {{
                        const codeStr = node.code ? `[${{node.code}}] ` : '';
                        const metaTextStr = `${{codeStr}}f:${{formattedFreq}}`;
                        const textLen = Math.max(node.display_label.length, metaTextStr.length);
                        node.cardWidth = Math.max(104, textLen * 8 + 24);
                        node.cardHeight = 52;
                    }} else {{
                        const internalLabelStr = `∑ ${{formattedFreq}}`;
                        node.cardWidth = Math.max(80, internalLabelStr.length * 8.5 + 24);
                        node.cardHeight = 38;
                    }}

                    measureNodeDimensions(node.left);
                    measureNodeDimensions(node.right);
                }}

                function renderTree(root) {{
                    edgesLayer.innerHTML = '';
                    nodesLayer.innerHTML = '';
                    nodeMap.clear();
                    edgeMap.clear();

                    function drawNode(node) {{
                        if (!node) return;

                        const isLeaf = node.is_leaf;
                        const formattedFreq = formatCompactNumber(node.freq);

                        // Draw Edges to Children
                        if (node.left) {{
                            drawEdge(node, node.left, '0');
                            drawNode(node.left);
                        }}
                        if (node.right) {{
                            drawEdge(node, node.right, '1');
                            drawNode(node.right);
                        }}

                        // Render Node Group
                        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
                        g.setAttribute('class', `tree-node ${{isLeaf ? 'node-leaf' : 'node-internal'}}`);
                        g.setAttribute('transform', `translate(${{node.x}}, ${{node.y}})`);
                        g.setAttribute('data-id', node.id);
                        g.setAttribute('data-label', node.display_label);

                        nodeMap.set(node.id, g);

                        const cardWidth = node.cardWidth;
                        const cardHeight = node.cardHeight;

                        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
                        rect.setAttribute('x', -cardWidth / 2);
                        rect.setAttribute('y', -cardHeight / 2);
                        rect.setAttribute('width', cardWidth);
                        rect.setAttribute('height', cardHeight);

                        if (isLeaf) {{
                            const codeStr = node.code ? `[${{node.code}}] ` : '';
                            const metaTextStr = `${{codeStr}}f:${{formattedFreq}}`;

                            const textChar = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                            textChar.setAttribute('class', 'node-char');
                            textChar.setAttribute('y', -8);
                            textChar.textContent = node.display_label;

                            const textMeta = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                            textMeta.setAttribute('class', 'node-code');
                            textMeta.setAttribute('y', 11);
                            textMeta.textContent = metaTextStr;

                            g.appendChild(rect);
                            g.appendChild(textChar);
                            g.appendChild(textMeta);
                        }} else {{
                            const internalLabelStr = `∑ ${{formattedFreq}}`;

                            const textFreq = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                            textFreq.setAttribute('class', 'node-freq');
                            textFreq.setAttribute('y', 0);
                            textFreq.textContent = internalLabelStr;

                            g.appendChild(rect);
                            g.appendChild(textFreq);
                        }}

                        // Hover Tooltip Events
                        g.addEventListener('mouseenter', (e) => showTooltip(e, node));
                        g.addEventListener('mouseleave', hideTooltip);

                        nodesLayer.appendChild(g);
                    }}

                    drawNode(root);
                }}

                function drawEdge(parent, child, bitVal) {{
                    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
                    path.setAttribute('class', 'edge-path');

                    const py = parent.y + ((parent.cardHeight || 38) / 2);
                    const cy = child.y - ((child.cardHeight || 52) / 2);
                    const deltaY = cy - py;
                    const midY = py + deltaY * 0.5;

                    const d = `M ${{parent.x}} ${{py}} C ${{parent.x}} ${{midY}}, ${{child.x}} ${{midY}}, ${{child.x}} ${{cy}}`;
                    path.setAttribute('d', d);
                    edgesLayer.appendChild(path);

                    // Edge Label Badge (0 or 1)
                    const edgeG = document.createElementNS('http://www.w3.org/2000/svg', 'g');
                    edgeG.setAttribute('class', `edge-label-group ${{bitVal === '0' ? 'left' : 'right'}}`);
                    const labelX = parent.x + (child.x - parent.x) * 0.5;
                    const labelY = py + deltaY * 0.5;
                    edgeG.setAttribute('transform', `translate(${{labelX}}, ${{labelY}})`);

                    const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
                    circle.setAttribute('r', 9);

                    const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                    text.setAttribute('class', 'edge-label-text');
                    text.textContent = bitVal;

                    edgeG.appendChild(circle);
                    edgeG.appendChild(text);
                    edgesLayer.appendChild(edgeG);

                    edgeMap.set(`${{parent.id}}->${{child.id}}`, {{ path, edgeG }});
                }}

                function populateStats(data) {{
                    const leavesElem = document.getElementById('stat-leaves');
                    const depthElem = document.getElementById('stat-depth');
                    const nodesElem = document.getElementById('stat-nodes');
                    const freqElem = document.getElementById('stat-freq');

                    leavesElem.textContent = formatCompactNumber(data.stats.leaves);
                    leavesElem.title = data.stats.leaves.toLocaleString();

                    depthElem.textContent = data.stats.max_depth;

                    nodesElem.textContent = formatCompactNumber(data.stats.total_nodes);
                    nodesElem.title = data.stats.total_nodes.toLocaleString();

                    freqElem.textContent = formatCompactNumber(data.stats.total_freq);
                    freqElem.title = data.stats.total_freq.toLocaleString();
                }}

                function populateCodeTable(leaves) {{
                    const tbody = document.getElementById('codes-tbody');
                    tbody.innerHTML = leaves.map(item => `
                        <tr>
                            <td class="char-tag">${{escapeHtml(item.display_label)}}</td>
                            <td title="${{item.freq.toLocaleString()}}">${{formatCompactNumber(item.freq)}}</td>
                            <td><span class="code-badge">${{item.code}}</span></td>
                        </tr>
                    `).join('');
                }}

                function escapeHtml(str) {{
                    return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
                }}

                // Decompression Simulator State Machine
                class DecompressSimulator {{
                    constructor() {{
                        this.root = null;
                        this.currentNode = null;
                        this.bitStream = '';
                        this.bitIndex = 0;
                        this.isPlaying = false;
                        this.speedMs = 250;
                        this.timer = null;
                        this.decodedText = '';
                        this.charCount = 0;
                        this.activeEdge = null;
                    }}

                    init(rootNode, bitStreamStr) {{
                        this.root = rootNode;
                        this.currentNode = rootNode;
                        this.bitStream = bitStreamStr || '010110';
                        this.reset();
                    }}

                    reset() {{
                        this.pause();
                        this.currentNode = this.root;
                        this.bitIndex = 0;
                        this.decodedText = '';
                        this.charCount = 0;
                        this.clearHighlights();

                        document.getElementById('stream-text').textContent = '';
                        document.getElementById('stream-count-stats').textContent = '0 chars';
                        document.getElementById('progress-bar-fill').style.width = '0%';
                        document.getElementById('bit-progress-text').textContent = `0 / ${{this.bitStream.length}}`;
                        
                        this.renderBitWindow();
                        if (this.currentNode) {{
                            this.highlightNode(this.currentNode.id, 'active-trace');
                        }}
                    }}

                    setSpeed(ms) {{
                        this.speedMs = parseInt(ms, 10);
                        if (this.speedMs <= 50) {{
                            document.body.classList.add('fast-sim');
                        }} else {{
                            document.body.classList.remove('fast-sim');
                        }}
                        if (this.isPlaying) {{
                            this.pause();
                            this.play();
                        }}
                    }}


                    togglePlay() {{
                        if (this.isPlaying) {{
                            this.pause();
                        }} else {{
                            this.play();
                        }}
                    }}

                    play() {{
                        if (this.bitIndex >= this.bitStream.length) {{
                            this.reset();
                        }}
                        this.isPlaying = true;
                        document.getElementById('btn-play-pause').textContent = '⏸ Pause';
                        document.getElementById('btn-play-pause').className = 'btn btn-accent';

                        const stepLoop = () => {{
                            if (!this.isPlaying) return;
                            const finished = this.stepForward();
                            if (finished || this.bitIndex >= this.bitStream.length) {{
                                this.pause();
                                return;
                            }}
                            this.timer = setTimeout(stepLoop, this.speedMs);
                        }};
                        this.timer = setTimeout(stepLoop, this.speedMs);
                    }}

                    pause() {{
                        this.isPlaying = false;
                        if (this.timer) {{
                            clearTimeout(this.timer);
                            this.timer = null;
                        }}
                        document.getElementById('btn-play-pause').textContent = '▶ Play';
                        document.getElementById('btn-play-pause').className = 'btn btn-primary';
                    }}

                    stepForward() {{
                        if (!this.currentNode || this.bitIndex >= this.bitStream.length) {{
                            return true;
                        }}

                        const bit = this.bitStream[this.bitIndex];
                        const nextNode = bit === '0' ? this.currentNode.left : this.currentNode.right;

                        if (!nextNode) return true;

                        // Highlight active edge and bit label
                        const edgeKey = `${{this.currentNode.id}}->${{nextNode.id}}`;
                        this.clearHighlights();
                        this.highlightEdge(edgeKey, bit);

                        this.currentNode = nextNode;
                        this.highlightNode(this.currentNode.id, 'active-trace');

                        // Leaf Reached -> Emit Character to Streaming Output
                        if (this.currentNode.is_leaf) {{
                            const rawChar = this.currentNode.char !== null ? this.currentNode.char : this.currentNode.display_label;
                            this.decodedText += rawChar;
                            this.charCount++;

                            this.flashLeafNode(this.currentNode.id);
                            this.appendToTerminal(rawChar);

                            // Reset traversal back to root for next character
                            this.currentNode = this.root;
                        }}

                        this.bitIndex++;
                        this.updateProgress();
                        this.renderBitWindow();

                        return this.bitIndex >= this.bitStream.length;
                    }}

                    highlightNode(nodeId, className) {{
                        const elem = nodeMap.get(nodeId);
                        if (elem) {{
                            elem.classList.add(className);
                        }}
                    }}

                    flashLeafNode(nodeId) {{
                        const elem = nodeMap.get(nodeId);
                        if (elem) {{
                            elem.classList.add('leaf-flash');
                            setTimeout(() => elem.classList.remove('leaf-flash'), 400);
                        }}
                    }}

                    highlightEdge(edgeKey, bitVal) {{
                        const edgeObj = edgeMap.get(edgeKey);
                        if (edgeObj) {{
                            edgeObj.path.classList.add(`active-edge-${{bitVal}}`);
                            edgeObj.edgeG.classList.add(`active-label-${{bitVal}}`);
                        }}
                    }}

                    clearHighlights() {{
                        nodeMap.forEach(g => {{
                            g.classList.remove('node-active-trace');
                        }});
                        edgeMap.forEach(obj => {{
                            obj.path.classList.remove('active-edge-0', 'active-edge-1');
                            obj.edgeG.classList.remove('active-label-0', 'active-label-1');
                        }});
                    }}

                    appendToTerminal(str) {{
                        const textElem = document.getElementById('stream-text');
                        textElem.textContent += str;

                        const countElem = document.getElementById('stream-count-stats');
                        countElem.textContent = `${{this.charCount}} chars decoded`;

                        const body = document.getElementById('terminal-body');
                        body.scrollTop = body.scrollHeight;
                    }}

                    renderBitWindow() {{
                        const win = document.getElementById('bit-window');
                        win.innerHTML = '';
                        const windowSize = 9;
                        const half = Math.floor(windowSize / 2);

                        const start = Math.max(0, this.bitIndex - half);
                        const end = Math.min(this.bitStream.length, start + windowSize);

                        for (let i = start; i < end; i++) {{
                            const cell = document.createElement('div');
                            const isCurr = i === this.bitIndex;
                            const bit = this.bitStream[i];
                            cell.className = `bit-cell ${{isCurr ? (bit === '0' ? 'active-bit-0' : 'active-bit-1') : ''}}`;
                            cell.textContent = bit;
                            win.appendChild(cell);
                        }}
                    }}

                    updateProgress() {{
                        const pct = (this.bitIndex / (this.bitStream.length || 1)) * 100;
                        document.getElementById('progress-bar-fill').style.width = `${{pct}}%`;
                        document.getElementById('bit-progress-text').textContent = `${{this.bitIndex}} / ${{this.bitStream.length}}`;
                    }}
                }}

                const simulator = new DecompressSimulator();

                function toggleSimPanel() {{
                    const dock = document.getElementById('sim-dock');
                    const isVisible = dock.style.display !== 'none';
                    if (isVisible) {{
                        dock.style.display = 'none';
                    }} else {{
                        dock.style.display = 'flex';
                    }}
                }}

                // Tooltip
                function showTooltip(e, node) {{
                    tooltip.style.display = 'block';
                    tooltip.innerHTML = node.is_leaf ? 
                        `<strong>Char:</strong> ${{escapeHtml(node.display_label)}}<br><strong>Count:</strong> ${{node.freq.toLocaleString()}}<br><strong>Bit Code:</strong> <code>${{node.code}}</code>` :
                        `<strong>Internal Subtree Node</strong><br><strong>Subtree Total Freq:</strong> ${{node.freq.toLocaleString()}}`;
                    moveTooltip(e);
                }}

                function moveTooltip(e) {{
                    const rect = document.getElementById('canvas-container').getBoundingClientRect();
                    tooltip.style.left = (e.clientX - rect.left + 15) + 'px';
                    tooltip.style.top = (e.clientY - rect.top + 15) + 'px';
                }}

                function hideTooltip() {{
                    tooltip.style.display = 'none';
                }}

                // Canvas Pan & Zoom
                const container = document.getElementById('canvas-container');
                container.addEventListener('mousedown', (e) => {{
                    if (e.target.closest('.zoom-controls') || e.target.closest('.sim-dock')) return;
                    isDragging = true;
                    startPan = {{ x: e.clientX - transform.x, y: e.clientY - transform.y }};
                }});

                window.addEventListener('mousemove', (e) => {{
                    if (isDragging) {{
                        transform.x = e.clientX - startPan.x;
                        transform.y = e.clientY - startPan.y;
                        applyTransform();
                    }}
                    if (tooltip.style.display === 'block') {{
                        moveTooltip(e);
                    }}
                }});

                window.addEventListener('mouseup', () => isDragging = false);

                container.addEventListener('wheel', (e) => {{
                    e.preventDefault();
                    const zoomFactor = e.deltaY < 0 ? 1.1 : 0.9;
                    zoomCanvas(zoomFactor, e.clientX, e.clientY);
                }}, {{ passive: false }});

                function zoomCanvas(factor, clientX, clientY) {{
                    const newScale = Math.min(Math.max(0.15, transform.scale * factor), 4.0);
                    if (clientX !== undefined && clientY !== undefined) {{
                        const rect = container.getBoundingClientRect();
                        const mouseX = clientX - rect.left;
                        const mouseY = clientY - rect.top;
                        transform.x = mouseX - (mouseX - transform.x) * (newScale / transform.scale);
                        transform.y = mouseY - (mouseY - transform.y) * (newScale / transform.scale);
                    }}
                    transform.scale = newScale;
                    applyTransform();
                }}

                function applyTransform() {{
                    viewport.setAttribute('transform', `translate(${{transform.x}}, ${{transform.y}}) scale(${{transform.scale}})`);
                }}

                function resetZoom() {{
                    centerTree();
                }}

                function centerTree() {{
                    if (!treeData.tree) return;
                    const containerWidth = container.clientWidth;
                    const containerHeight = container.clientHeight;
                    
                    let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
                    function getBounds(n) {{
                        if (!n) return;
                        if (n.x < minX) minX = n.x;
                        if (n.x > maxX) maxX = n.x;
                        if (n.y < minY) minY = n.y;
                        if (n.y > maxY) maxY = n.y;
                        getBounds(n.left);
                        getBounds(n.right);
                    }}
                    getBounds(treeData.tree);

                    const treeWidth = (maxX - minX) + 160;
                    const treeHeight = (maxY - minY) + 160;

                    const scaleX = (containerWidth - 80) / (treeWidth || 1);
                    const scaleY = (containerHeight - 120) / (treeHeight || 1);
                    const scale = Math.min(1.0, Math.max(0.2, Math.min(scaleX, scaleY)));

                    transform.scale = scale;
                    transform.x = (containerWidth - (maxX + minX) * scale) / 2;
                    transform.y = 50;
                    applyTransform();
                }}

                function searchTree(query) {{
                    const nodes = document.querySelectorAll('.tree-node');
                    nodes.forEach(n => n.classList.remove('node-highlight'));

                    if (!query.trim()) return;
                    const q = query.toLowerCase();

                    nodes.forEach(n => {{
                        const label = (n.getAttribute('data-label') || '').toLowerCase();
                        if (label.includes(q)) {{
                            n.classList.add('node-highlight');
                        }}
                    }});
                }}

                function exportSVG() {{
                    const clone = svg.cloneNode(true);
                    clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
                    const svgData = new XMLSerializer().serializeToString(clone);
                    const blob = new Blob([svgData], {{ type: 'image/svg+xml;charset=utf-8' }});
                    const url = URL.createObjectURL(blob);
                    const link = document.createElement('a');
                    link.href = url;
                    link.download = 'huffman_tree.svg';
                    document.body.appendChild(link);
                    link.click();
                    document.body.removeChild(link);
                }}

                // Initialize on load
                window.addEventListener('DOMContentLoaded', init);
            </script>
        </body>
        </html>
        """
        return html_template

    def render_to_file(self, root: HuffmanNode | None, output_filepath: str, title: str = "Huffman Tree", bit_stream: str = "", sample_text: str = ""):
        """
        Renders tree root node to an interactive HTML output file.
        Creates parent directories if necessary.
        """
        html_content = self.generate_html(root, file_title=title, bit_stream=bit_stream, sample_text=sample_text)
        os.makedirs(os.path.dirname(os.path.abspath(output_filepath)), exist_ok=True)
        with open(output_filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return output_filepath
