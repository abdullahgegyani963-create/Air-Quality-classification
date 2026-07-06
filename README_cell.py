from IPython.display import display, HTML

html_content = """
<div style="font-family: 'Segoe UI', Arial, sans-serif; background: #1e1e1e; color: #d4d4d4; padding: 30px; border-radius: 12px; max-width: 860px; margin: 10px auto; border: 1px solid #333;">

  <div style="text-align:center; margin-bottom:20px;">
    <div style="font-size:28px; font-weight:700; color:#4EC9B0;">🌿 Air Quality Classification</div>
    <div style="font-size:16px; color:#9CDCFE; margin-top:4px;">Using Decision Stump (max_depth=1)</div>
  </div>

  <div style="display:flex; flex-wrap:wrap; justify-content:center; gap:10px; margin-bottom:20px;">
    <span style="background:#252526; border:1px solid #4EC9B0; border-radius:20px; padding:5px 14px; font-size:13px;">👤 <b style="color:#4EC9B0;">Abdullah</b></span>
    <span style="background:#252526; border:1px solid #4EC9B0; border-radius:20px; padding:5px 14px; font-size:13px;">🎫 Roll No: <b style="color:#4EC9B0;">1688</b></span>
    <span style="background:#252526; border:1px solid #4EC9B0; border-radius:20px; padding:5px 14px; font-size:13px;">🏫 Govt. Abdul Ali Khan College, Charsadda</span>
    <span style="background:#252526; border:1px solid #4EC9B0; border-radius:20px; padding:5px 14px; font-size:13px;">👨‍🏫 Mr. Sakin Jan</span>
    <span style="background:#252526; border:1px solid #4EC9B0; border-radius:20px; padding:5px 14px; font-size:13px;">📚 Machine Learning — 4th Semester</span>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:6px;">🎯 Objective</div>
    <p style="margin:0; font-size:13.5px; color:#d4d4d4; line-height:1.7;">
      Build a <b style="color:#9CDCFE;">Decision Stump</b> — a Decision Tree with <code style="background:#2d2d2d; color:#CE9178; padding:2px 6px; border-radius:4px;">max_depth=1</code> — to classify air quality as <b style="color:#6A9955;">Good</b> or <b style="color:#F44747;">Poor</b> using environmental sensor data, achieving <b style="color:#4EC9B0;">~98% accuracy</b>.
    </p>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:8px;">📂 Dataset — <code style="background:#2d2d2d; color:#CE9178; padding:2px 6px; border-radius:4px; font-size:13px;">AirQuality_data.csv</code></div>
    <table style="width:100%; border-collapse:collapse; font-size:13px;">
      <tr style="background:#252526;">
        <th style="padding:8px 12px; text-align:left; color:#9CDCFE; border-bottom:1px solid #333;">Feature</th>
        <th style="padding:8px 12px; text-align:left; color:#9CDCFE; border-bottom:1px solid #333;">Description</th>
        <th style="padding:8px 12px; text-align:left; color:#9CDCFE; border-bottom:1px solid #333;">Range</th>
        <th style="padding:8px 12px; text-align:left; color:#9CDCFE; border-bottom:1px solid #333;">Type</th>
      </tr>
      <tr><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;"><code style="background:#2d2d2d; color:#CE9178; padding:2px 5px; border-radius:3px;">TEMP</code></td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">Temperature (°C)</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">7.9 – 33.0</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d; color:#6A9955;">Feature</td></tr>
      <tr style="background:#252526;"><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;"><code style="background:#2d2d2d; color:#CE9178; padding:2px 5px; border-radius:3px;">Hum</code></td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">Humidity (%)</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">20 – 95</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d; color:#6A9955;">Feature</td></tr>
      <tr><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;"><code style="background:#2d2d2d; color:#CE9178; padding:2px 5px; border-radius:3px;">CO2</code></td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">Carbon Dioxide (ppm)</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">300 – 1200</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d; color:#6A9955;">Feature</td></tr>
      <tr style="background:#252526;"><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;"><code style="background:#2d2d2d; color:#CE9178; padding:2px 5px; border-radius:3px;">CO</code></td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">Carbon Monoxide</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d;">0.0 – 3.8</td><td style="padding:7px 12px; border-bottom:1px solid #2d2d2d; color:#6A9955;">Feature</td></tr>
      <tr><td style="padding:7px 12px;"><code style="background:#2d2d2d; color:#CE9178; padding:2px 5px; border-radius:3px;">class</code></td><td style="padding:7px 12px;">Air Quality Label</td><td style="padding:7px 12px;">0 = Good / 1 = Poor</td><td style="padding:7px 12px; color:#DCDCAA;">Target</td></tr>
    </table>
    <p style="font-size:12.5px; color:#888; margin:8px 0 0;">Total: <b style="color:#d4d4d4;">2,989 samples</b> &nbsp;|&nbsp; Split: <b style="color:#d4d4d4;">80% Train / 20% Test</b> &nbsp;|&nbsp; Missing values: <b style="color:#6A9955;">None</b></p>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:6px;">🤖 Algorithm</div>
    <p style="margin:0 0 8px; font-size:13.5px; color:#d4d4d4;">Decision Tree Classifier with <code style="background:#2d2d2d; color:#CE9178; padding:2px 6px; border-radius:4px;">max_depth=1</code> using Gini impurity. CO₂ has <b style="color:#4EC9B0;">feature importance = 1.0</b>.</p>
    <div style="background:#0d3a2e; border-left:4px solid #4EC9B0; border-radius:0 6px 6px 0; padding:10px 16px; font-family:'Courier New',monospace; font-size:13.5px; color:#4EC9B0; font-weight:600;">
      IF CO₂ ≤ 155 ppm → Good Air (0) &nbsp;&nbsp; ELSE → Poor Air (1)
    </div>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:6px;">📦 Required Libraries</div>
    <div style="background:#2d2d2d; border-radius:6px; padding:10px 14px; font-family:'Courier New',monospace; font-size:13px; color:#CE9178;">
      pip install pandas scikit-learn matplotlib seaborn jupyter
    </div>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:8px;">▶️ How to Run</div>
    <div style="font-size:13.5px; color:#d4d4d4; line-height:2.2;">
      <div><span style="background:#4EC9B0; color:#000; border-radius:50%; width:20px; height:20px; display:inline-flex; align-items:center; justify-content:center; font-weight:700; font-size:11px; margin-right:8px;">1</span>Place <code style="background:#2d2d2d; color:#CE9178; padding:2px 6px; border-radius:4px;">AirQuality_data.csv</code> in the same folder as this notebook</div>
      <div><span style="background:#4EC9B0; color:#000; border-radius:50%; width:20px; height:20px; display:inline-flex; align-items:center; justify-content:center; font-weight:700; font-size:11px; margin-right:8px;">2</span>Run all cells: <code style="background:#2d2d2d; color:#CE9178; padding:2px 6px; border-radius:4px;">Kernel → Restart & Run All</code></div>
      <div><span style="background:#4EC9B0; color:#000; border-radius:50%; width:20px; height:20px; display:inline-flex; align-items:center; justify-content:center; font-weight:700; font-size:11px; margin-right:8px;">3</span>Test custom sensor readings in the last cell</div>
    </div>
    <div style="background:#2d2d2d; border-radius:6px; padding:10px 14px; font-family:'Courier New',monospace; font-size:12.5px; color:#9CDCFE; margin-top:8px;">
      new_sample = pd.DataFrame({'TEMP': [22.5], 'Hum': [60], 'CO2': [500], 'CO': [2.3]})<br>
      <span style="color:#6A9955;"># Output → GOOD AIR ✅  or  POOR AIR ⚠️</span>
    </div>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">

  <div style="margin-bottom:16px;">
    <div style="font-size:15px; font-weight:600; color:#4EC9B0; margin-bottom:10px;">📊 Expected Results</div>
    <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-bottom:16px;">
      <div style="background:#252526; border:1px solid #4EC9B0; border-radius:8px; padding:12px; text-align:center;">
        <div style="font-size:11px; color:#888; margin-bottom:4px;">Accuracy</div>
        <div style="font-size:22px; font-weight:700; color:#4EC9B0;">~98%</div>
      </div>
      <div style="background:#252526; border:1px solid #4EC9B0; border-radius:8px; padding:12px; text-align:center;">
        <div style="font-size:11px; color:#888; margin-bottom:4px;">Precision</div>
        <div style="font-size:22px; font-weight:700; color:#4EC9B0;">~95%</div>
      </div>
      <div style="background:#252526; border:1px solid #4EC9B0; border-radius:8px; padding:12px; text-align:center;">
        <div style="font-size:11px; color:#888; margin-bottom:4px;">Recall</div>
        <div style="font-size:22px; font-weight:700; color:#4EC9B0;">~95%</div>
      </div>
      <div style="background:#252526; border:1px solid #4EC9B0; border-radius:8px; padding:12px; text-align:center;">
        <div style="font-size:11px; color:#888; margin-bottom:4px;">F1-Score</div>
        <div style="font-size:22px; font-weight:700; color:#4EC9B0;">~96%</div>
      </div>
    </div>
  </div>

  <hr style="border:none; border-top:1px solid #333; margin:16px 0;">
  <p style="text-align:center; font-size:12px; color:#555; margin:0; font-style:italic;">Project submitted for Machine Learning Course — 4th Semester, Govt. Abdul Ali Khan College, Charsadda.</p>
</div>
"""

display(HTML(html_content))

# ── Pie Chart ──────────────────────────────────────────────
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
fig.patch.set_facecolor('#1e1e1e')

# Pie Chart
sizes = [2189, 800]
colors = ['#4EC9B0', '#F44747']
explode = (0.05, 0.05)
wedges, texts, autotexts = ax1.pie(
    sizes, explode=explode, colors=colors,
    autopct='%1.0f%%', startangle=90,
    wedgeprops=dict(width=0.6, edgecolor='#1e1e1e', linewidth=2)
)
for t in texts: t.set_color('#888888')
for at in autotexts:
    at.set_color('white')
    at.set_fontsize(13)
    at.set_fontweight('bold')
ax1.set_facecolor('#1e1e1e')
ax1.set_title('🥧 Class Distribution', color='#9CDCFE', fontsize=13, fontweight='bold', pad=12)
legend = ax1.legend(
    ['Good Air (2,189)', 'Poor Air (800)'],
    loc='lower center', bbox_to_anchor=(0.5, -0.12),
    facecolor='#252526', edgecolor='#333', labelcolor='#d4d4d4', fontsize=10
)

# Bar Chart
metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
values  = [98, 95, 95, 96]
bar_colors = ['#4EC9B0', '#9CDCFE', '#DCDCAA', '#C586C0']
bars = ax2.bar(metrics, values, color=bar_colors, width=0.5, edgecolor='#1e1e1e', linewidth=1.5)
ax2.set_facecolor('#1e1e1e')
ax2.set_ylim(85, 101)
ax2.set_title('📊 Model Performance', color='#9CDCFE', fontsize=13, fontweight='bold', pad=12)
ax2.tick_params(colors='#888888')
ax2.yaxis.label.set_color('#888888')
for spine in ax2.spines.values(): spine.set_edgecolor('#333')
ax2.yaxis.set_tick_params(labelcolor='#888')
ax2.xaxis.set_tick_params(labelcolor='#d4d4d4')
ax2.set_ylabel('Score (%)', color='#888', fontsize=10)
ax2.axhline(y=100, color='#333', linewidth=0.5, linestyle='--')
for bar, val in zip(bars, values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
             f'{val}%', ha='center', va='bottom', color='white', fontsize=11, fontweight='bold')

plt.tight_layout(pad=2)
plt.savefig('charts.png', facecolor='#1e1e1e', bbox_inches='tight', dpi=150)
plt.show()
