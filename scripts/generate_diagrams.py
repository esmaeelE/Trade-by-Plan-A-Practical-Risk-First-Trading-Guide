#!/usr/bin/env python3
"""Generate custom educational diagram images for src/img/.

Covers all custom (non-original-PDF, non-people-photo) top-level images in src/img.
Original book images (pat-*, sheet-*, strategy-*, candle-*) and src/img/people/* are excluded.
"""
from __future__ import annotations
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'src' / 'img'
OUT.mkdir(parents=True, exist_ok=True)

BG = '#FBFAF6'
INK = '#183B34'
MUTED = '#5A6A66'
TEAL = '#2E7D6B'
RED = '#C96B5C'
BLUE = '#5A7D8A'
AMBER = '#C97A2B'
LINE = '#355C67'


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=160, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print('wrote', path.name)


def title_from_name(name: str) -> str:
    base = name.rsplit('.', 1)[0]
    return base.replace('-', ' ').replace('_', ' ').strip().title()


def new_ax(w=10.8, h=4.8):
    fig, ax = plt.subplots(figsize=(w, h), dpi=160)
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis('off')
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    return fig, ax


def card(name, title=None, bullets=None, footer=None, accent=TEAL):
    title = title or title_from_name(name)
    bullets = bullets or []
    fig, ax = new_ax()
    ax.text(5.4, 4.35, title, ha='center', fontsize=20, fontweight='bold', color=INK)
    box_h = 2.7
    ax.add_patch(FancyBboxPatch((0.8, 0.95), 9.2, box_h, boxstyle='round,pad=0.02,rounding_size=0.12',
                                 facecolor='#EEF5F2', edgecolor=accent, linewidth=1.5))
    if bullets:
        y = 3.15
        for b in bullets[:5]:
            ax.text(1.25, y, f'• {b}', fontsize=11.5, color='#2F3F3B', va='top')
            y -= 0.52
    else:
        ax.text(5.4, 2.3, 'Educational diagram', ha='center', fontsize=12, color=MUTED)
    if footer:
        ax.text(5.4, 0.35, footer, ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, name)


def line_chart(name, title=None, xs=None, ys=None, hlines=None, points=None, footer=None, note=None):
    title = title or title_from_name(name)
    fig, ax = new_ax()
    ax.text(5.4, 4.45, title, ha='center', fontsize=18, fontweight='bold', color=INK)
    if hlines:
        for y, label, color, ls in hlines:
            ax.plot([1, 9.5], [y, y], color=color, lw=1.8, ls=ls)
            ax.text(9.55, y, label, va='center', fontsize=9, color=color)
    if xs is None or ys is None:
        xs = np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0])
        ys = np.array([1.2,2.0,1.4,2.4,1.8,2.8,2.2,3.0,2.6,3.4,3.8])
    ax.plot(xs, ys, color=LINE, lw=2.4)
    for p in (points or []):
        x, y, label, color = p
        ax.scatter([x], [y], color=color, s=35, zorder=3)
        ax.text(x + 0.08, y + 0.18, label, fontsize=9, color=color)
    if note:
        ax.text(5.4, 0.55, note, ha='center', fontsize=10, color='#3F5A54',
                bbox=dict(boxstyle='round,pad=0.35', facecolor='#EEF5F2', edgecolor='#B7D3C8'))
    if footer:
        ax.text(5.4, 0.18, footer, ha='center', fontsize=9, color=MUTED, style='italic')
    save(fig, name)


def flow(name, title=None, steps=None, footer=None):
    title = title or title_from_name(name)
    steps = steps or ['Plan', 'Execute', 'Review']
    fig, ax = new_ax(11.2, 3.6)
    ax.set_ylim(0.4, 3.6)
    ax.text(5.6, 3.25, title, ha='center', fontsize=18, fontweight='bold', color=INK)
    n = len(steps)
    w = min(1.8, (10.2 - 0.3*(n-1)) / n)
    total = n*w + (n-1)*0.3
    x0 = (11.2-total)/2
    for i, s in enumerate(steps):
        x = x0 + i*(w+0.3)
        ax.add_patch(FancyBboxPatch((x,1.6), w, 1.0, boxstyle='round,pad=0.02,rounding_size=0.1',
                                     facecolor='#DCEBE6', edgecolor='#2E6B5A'))
        ax.text(x+w/2, 2.1, s, ha='center', va='center', fontsize=10, fontweight='bold', color=INK)
        if i < n-1:
            ax.annotate('', xy=(x+w+0.28,2.1), xytext=(x+w+0.02,2.1), arrowprops=dict(arrowstyle='->', lw=1.5, color='#6A8F86'))
    if footer:
        ax.text(5.6, 0.75, footer, ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, name)

# --- specific/high-value diagrams ---

def gen_cover():
    fig,ax=plt.subplots(figsize=(12,6.3),dpi=160)
    ax.set_xlim(0,12); ax.set_ylim(0,6.3); ax.axis('off')
    fig.patch.set_facecolor('#F6F8F5'); ax.set_facecolor('#F6F8F5')
    ax.add_patch(Rectangle((0,0),12,6.3,color='#183B34'))
    ax.add_patch(Rectangle((0,0),12,1.2,color='#24584C',alpha=0.9))
    x=np.linspace(1,11,30)
    y=2.2+0.015*(x-1)**3 - 0.15*(x-6)**2/6 + 0.4*np.sin(x)
    y = 2.2 + (y-y.min())*0.9
    ax.plot(x,y,color='#9FE0C8',lw=3)
    ax.fill_between(x,1.2,y,color='#9FE0C8',alpha=0.12)
    ax.text(1.0,5.2,'The Practical',fontsize=34,fontweight='bold',color='white')
    ax.text(1.0,4.3,'Trading Guide',fontsize=34,fontweight='bold',color='#D7F3E8')
    ax.text(1.0,3.4,'Basics • Psychology • Risk • Strategies • Chart Patterns',fontsize=12,color='#D7E8E2')
    ax.text(1.0,0.55,'Risk first. Wait for confirmation. Trade the plan.',fontsize=11,color='#EAF6F1',style='italic')
    for i,t in enumerate(['Risk','Plan','Execute','Journal']):
        bx=8.2+(i%2)*1.7; by=4.8-(i//2)*0.9
        ax.add_patch(FancyBboxPatch((bx,by),1.4,0.55,boxstyle='round,pad=0.02,rounding_size=0.08',facecolor='#24584C',edgecolor='#9FE0C8'))
        ax.text(bx+0.7,by+0.28,t,ha='center',va='center',color='white',fontsize=10,fontweight='bold')
    save(fig,'cover.png')

def gen_intro_roadmap():
    flow('intro-roadmap.png','Trading Learning Roadmap', ['Learn Basics','Manage Risk','Build Discipline','Read Price','Execute'],
         'Start with survival (risk + discipline), then add setups, then measure results.')

def gen_risk_reward():
    fig, ax = new_ax(10,5.2)
    ax.text(5,4.85,'Risk / Reward (R:R) Example',ha='center',fontsize=18,fontweight='bold',color=INK)
    x=2.0
    ax.plot([x,x],[0.8,4.0],color='#7A8A86',lw=2)
    for y,label,c in [(1.2,'Stop Loss',RED),(2.2,'Entry',BLUE),(4.0,'Target',TEAL)]:
        ax.plot([x-0.2,x+2.8],[y,y],color=c,lw=2); ax.text(x+2.9,y,label,va='center',fontsize=11,fontweight='bold',color=c)
    ax.add_patch(Rectangle((x+0.2,1.2),1.2,1.0,facecolor='#F2D9D5',edgecolor=RED))
    ax.text(x+0.8,1.7,'Risk\n1R',ha='center',va='center',fontsize=11,fontweight='bold',color='#A44A3D')
    ax.add_patch(Rectangle((x+0.2,2.2),1.2,1.8,facecolor='#DCEFE7',edgecolor=TEAL))
    ax.text(x+0.8,3.1,'Reward\n2R',ha='center',va='center',fontsize=11,fontweight='bold',color='#1F6A53')
    ax.text(5,0.25,'Define stop and target before entry. A good R:R does not guarantee a win.',ha='center',fontsize=9.5,color=MUTED,style='italic')
    save(fig,'risk-reward.png')

def gen_breakout_retest():
    line_chart('breakout-retest.png','Breakout + Retest + Confirmation',
               xs=np.array([1.0,1.8,2.5,3.2,4.0,4.8,5.4,6.1,6.7,7.5,8.4]),
               ys=np.array([1.2,2.1,1.4,2.2,1.5,2.9,2.5,2.35,2.7,3.3,3.8]),
               hlines=[(2.4,'Resistance / Neckline',BLUE,'--')],
               points=[(4.8,2.9,'1. Breakout',AMBER),(6.1,2.35,'2. Retest',TEAL),(6.7,2.7,'3. Confirm',TEAL)],
               footer='The retest + confirmation filters many failed breakouts.')


def gen_supply_demand():
    card('supply-demand.png','Price Moves with Supply and Demand',
         ['More buyers (demand) can push price up.','More sellers (supply) can push price down.','Trade the balance with risk control.'],
         'Trading is reading this balance and managing risk.')

def gen_trading_workflow():
    flow('trading-workflow.png','Simple Trading Workflow',['Choose market','Plan trade','Control risk','Execute','Review'])

def gen_trading_journal_loop():
    flow('trading-journal-loop.png','Trading Journal Loop',['Plan','Execute','Record','Review','Improve'],'The loop turns experience into progress.')

def gen_daily_routine():
    flow('daily-trading-routine.png','Daily Trading Routine',['Prepare','Mark Levels','Wait for Setup','Execute by Plan','Journal / Review'],'A routine reduces improvisation.')

def gen_bot_workflow():
    flow('bot-workflow.png','Computer-Aided Trading Workflow',['Idea','Rules','Backtest','Paper Trade','Small Live + Monitor'])

def gen_trade_lifecycle():
    flow('trade-lifecycle.png','Trade Lifecycle',['Context','Plan','Execute','Manage','Journal'])

def gen_support_resistance_zones():
    line_chart('support-resistance-zones.png','Support and Resistance Zones',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0]),
        ys=np.array([1.5,2.2,1.4,2.3,1.5,2.4,1.6,2.5,1.7,2.8,2.0]),
        hlines=[(2.45,'Resistance zone',RED,'--'),(1.45,'Support zone',TEAL,'--')],
        points=[(4.2,1.5,'Bounce',TEAL),(5.8,2.4,'Rejection',RED)],
        footer='Use zones, not single-pixel lines.')

def gen_stop_loss_invalidation():
    line_chart('stop-loss-invalidation.png','Stop-Loss and Invalidation',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2]),
        ys=np.array([1.6,2.3,1.8,2.7,2.1,2.6,2.2,1.9,1.5,1.2]),
        hlines=[(1.75,'Invalidation / stop area',RED,'--')],
        points=[(4.2,2.1,'Entry context',BLUE),(8.2,1.2,'Stop protects capital',RED)],
        footer='Place stop where the trade idea is invalid.')

def gen_risk_based_sizing():
    card('risk-based-sizing.png','Risk-Based Position Sizing',
         ['Choose risk % (e.g. 0.5%-1%).','Measure entry-to-stop distance.','Position size = risk $ / stop distance.','Bigger stop = smaller size.'],
         'Risk is controlled before entry.')

def gen_position_sizing():
    card('position-sizing.png','Position Sizing',
         ['Account risk is fixed.','Stop distance sets size.','Do not size from emotion.'],
         'Size follows risk, not conviction.')

def gen_capital_protection():
    card('capital-protection.png','Capital Protection First',
         ['Survive losing streaks.','Small risk per trade.','No revenge trades.','Protect mental capital too.'],
         'A trader with capital can trade tomorrow.')

def gen_security_layers():
    fig, ax = new_ax(11.2, 5.6)
    ax.text(5.6, 5.25, 'Account Security: Defense in Depth', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    layers = [
        ('Device & network', 'Clean device, updated software, no public Wi-Fi or screen sharing', '#EAF2EF', BLUE),
        ('Account login', 'Unique password, TOTP or hardware 2FA, login alerts, recovery codes offline', '#E4EFEB', TEAL),
        ('Platform permissions', 'API keys without withdrawal rights, IP allowlist, withdrawal allowlist', '#DCEBE6', '#2E6B5A'),
        ('Custody', 'Only working capital on the venue; the rest in your own cold wallet', '#CFE4DD', '#245A4D'),
    ]
    y = 4.65
    for name, detail, fill, edge in layers:
        ax.add_patch(FancyBboxPatch((0.7, y-0.66), 9.8, 0.66,
                                    boxstyle='round,pad=0.02,rounding_size=0.1',
                                    facecolor=fill, edgecolor=edge, linewidth=1.4))
        ax.text(1.05, y-0.33, name, ha='left', va='center', fontsize=11.5,
                fontweight='bold', color=INK)
        ax.text(4.05, y-0.33, detail, ha='left', va='center', fontsize=9.5, color='#2F3F3B')
        y -= 0.86
    ax.annotate('', xy=(5.6, 1.02), xytext=(5.6, 1.36),
                arrowprops=dict(arrowstyle='-|>', lw=2, color=LINE))
    ax.add_patch(FancyBboxPatch((3.2, 0.42), 4.8, 0.6,
                                boxstyle='round,pad=0.02,rounding_size=0.1',
                                facecolor='#F6E7D4', edgecolor=AMBER, linewidth=1.6))
    ax.text(5.6, 0.72, 'Your capital', ha='center', va='center', fontsize=13,
            fontweight='bold', color=INK)
    ax.text(5.6, 0.12, 'Each layer fails on its own; the inner layers still protect the funds.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'security-layers.png')

def gen_correlated_risk():
    fig, ax = new_ax(11.2, 5.6)
    ax.text(5.6, 5.3, 'Correlation: Three Tickets, One Risk', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    bw, bh, by = 2.5, 0.9, 4.05
    for name, x in [('BTC long', 1.15), ('ETH long', 4.35), ('SOL long', 7.55)]:
        ax.add_patch(FancyBboxPatch((x, by), bw, bh, boxstyle='round,pad=0.02,rounding_size=0.1',
                                    facecolor='#E4EFEB', edgecolor=TEAL, linewidth=1.5))
        ax.text(x + bw/2, by + 0.57, name, ha='center', va='center', fontsize=12.5,
                fontweight='bold', color=INK)
        ax.text(x + bw/2, by + 0.26, '0.5% risk', ha='center', va='center',
                fontsize=10, color=MUTED)
        ax.annotate('', xy=(5.6, 2.98), xytext=(x + bw/2, by),
                    arrowprops=dict(arrowstyle='-|>', lw=1.6, color='#6A8F86'))
    ax.add_patch(FancyBboxPatch((2.6, 2.15), 6.0, 0.8, boxstyle='round,pad=0.02,rounding_size=0.1',
                                facecolor='#F6E7D4', edgecolor=AMBER, linewidth=1.6))
    ax.text(5.6, 2.55, 'Same cause: BTC drops', ha='center', va='center',
            fontsize=13, fontweight='bold', color=INK)
    ax.annotate('', xy=(5.6, 1.47), xytext=(5.6, 2.13),
                arrowprops=dict(arrowstyle='-|>', lw=2, color=LINE))
    ax.add_patch(FancyBboxPatch((2.6, 0.67), 6.0, 0.8, boxstyle='round,pad=0.02,rounding_size=0.1',
                                facecolor='#F3DCD6', edgecolor=RED, linewidth=1.6))
    ax.text(5.6, 1.07, '1.5% lost from one decision', ha='center', va='center',
            fontsize=13, fontweight='bold', color=INK)
    ax.text(5.6, 0.18, 'Three tickets, one risk. Count causes, not tickers.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'correlated-risk.png')

def gen_costs_and_pnl():
    fig, ax = plt.subplots(figsize=(10.8, 5.2), dpi=160)
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    fig.subplots_adjust(bottom=0.24)
    groups = ['Win: target hit', 'Loss: stop hit']
    gross = [2.0, -1.0]
    net = [1.4, -1.4]
    x = np.arange(len(groups)); w = 0.34
    ax.bar(x - w/2, gross, w, color=TEAL, edgecolor='#2E6B5A', label='Chart result (gross)')
    ax.bar(x + w/2, net, w, color=AMBER, edgecolor='#B0651F', label='After costs (net)')
    ax.axhline(0, color='#888', lw=1)
    for xi, v in zip(x - w/2, gross):
        ax.text(xi, v + (0.10 if v > 0 else -0.24), f'{v:+.1f}R', ha='center',
                fontsize=11.5, fontweight='bold', color=INK)
    for xi, v in zip(x + w/2, net):
        ax.text(xi, v + (0.10 if v > 0 else -0.24), f'{v:+.1f}R', ha='center',
                fontsize=11.5, fontweight='bold', color='#8A4B12')
    ax.set_xticks(x); ax.set_xticklabels(groups, fontsize=12.5, color=INK)
    ax.set_ylabel('Result in R', fontsize=11, color=INK)
    ax.set_ylim(-2.1, 2.7)
    ax.set_title('Costs turn gross into net', fontsize=17, fontweight='bold', color=INK, pad=16)
    ax.legend(fontsize=10, frameon=False, loc='upper right')
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#BBB'); ax.spines['bottom'].set_color('#BBB')
    ax.tick_params(colors=MUTED)
    ax.grid(axis='y', color='#E3E0D8', lw=0.8); ax.set_axisbelow(True)
    fig.text(0.5, 0.045, 'Fees, spread, and slippage cut winners and widen losses.',
             ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'costs-and-pnl.png')

def gen_order_book():
    fig, ax = new_ax(11.2, 5.6)
    ax.text(5.6, 5.15, 'Order Book: Bid, Ask, and Spread', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    ax.text(2.7, 4.6, 'BIDS (buy orders)', ha='center', fontsize=11.5,
            fontweight='bold', color='#2E6B5A')
    ax.text(8.5, 4.6, 'ASKS (sell orders)', ha='center', fontsize=11.5,
            fontweight='bold', color='#C96B5C')
    asks = [(100.03, 35), (100.02, 45), (100.01, 60)]
    bids = [(99.99, 50), (99.98, 40), (99.97, 30)]
    ys = [4.2, 3.6, 3.05]
    scale = 3.0 / 60.0
    for (price, size), y in zip(asks, ys):
        ax.add_patch(Rectangle((5.9, y - 0.2), size * scale, 0.4,
                               facecolor='#F3DCD6', edgecolor='#C96B5C', linewidth=1.2))
        ax.text(5.75, y, f'{price:.2f}', ha='right', va='center', fontsize=11,
                fontweight='bold', color='#A8503F')
        ax.text(5.9 + size * scale / 2, y, str(size), ha='center', va='center',
                fontsize=10, color='#A8503F')
    for (price, size), y in zip(bids, [1.75, 1.15, 0.55]):
        ax.add_patch(Rectangle((5.3 - size * scale, y - 0.2), size * scale, 0.4,
                               facecolor='#DCEBE6', edgecolor='#2E6B5A', linewidth=1.2))
        ax.text(5.45, y, f'{price:.2f}', ha='left', va='center', fontsize=11,
                fontweight='bold', color='#2E6B5A')
        ax.text(5.3 - size * scale / 2, y, str(size), ha='center', va='center',
                fontsize=10, color='#2E6B5A')
    ax.text(5.6, 2.62, 'spread 0.01', ha='center', fontsize=10.5,
            fontweight='bold', color=INK)
    ax.annotate('', xy=(5.3, 2.35), xytext=(5.9, 2.35),
                arrowprops=dict(arrowstyle='<|-|>', lw=1.8, color=LINE))
    ax.text(5.6, 0.1, 'Best bid is where your sell fills; best ask is where your buy fills. The gap is a cost.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'order-book-liquidity.png')

def gen_market_types():
    fig, ax = new_ax(11.2, 4.8)
    ax.text(5.6, 4.4, 'Market Types at a Glance', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    cards = [
        ('Spot', ['Own the asset', 'No liquidation risk', 'Long or short'], '#E4EFEB', TEAL),
        ('Perpetuals', ['No expiry date', 'Funding rate applies', 'Leverage can liquidate'], '#E7EFF2', BLUE),
        ('Futures', ['Fixed expiry date', 'Settlement rules', 'Regulated venues'], '#F6E7D4', AMBER),
        ('Options', ['Defined premium risk', 'Time decay costs you', 'Pricing is complex'], '#F3DCD6', RED),
    ]
    w, h, y0 = 2.3, 2.7, 1.1
    for i, (name, lines, fill, edge) in enumerate(cards):
        x = 0.25 + i * 2.8
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=fill, edgecolor=edge, linewidth=1.6))
        ax.text(x + w/2, y0 + h - 0.42, name, ha='center', va='center',
                fontsize=13, fontweight='bold', color=INK)
        for j, line in enumerate(lines):
            ax.text(x + w/2, y0 + h - 1.0 - j * 0.5, line, ha='center', va='center',
                    fontsize=9.5, color='#2F3F3B')
    ax.text(5.6, 0.5, 'Match the product to the risk you can survive, not to the leverage it offers.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'market-types.png')

def gen_grading_gate():
    fig, ax = new_ax(11.2, 4.6)
    ax.text(5.6, 4.2, 'Before Entry: Grade the Setup', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    ax.add_patch(FancyBboxPatch((0.4, 2.0), 2.9, 1.4, boxstyle='round,pad=0.02,rounding_size=0.12',
                                facecolor='#EEF5F2', edgecolor=TEAL, linewidth=1.6))
    ax.text(1.85, 3.0, 'Your setup', ha='center', va='center', fontsize=13,
            fontweight='bold', color=INK)
    ax.text(1.85, 2.5, 'graded against the rubric', ha='center', va='center',
            fontsize=9.5, color=MUTED)
    rows = [
        ('A+', 'Take it, if risk rules allow', 3.35, '#DCEBE6', '#2E6B5A'),
        ('B', 'Watch or paper trade only', 2.25, '#F6E7D4', '#C97A2B'),
        ('No-trade', 'Skip it. Log it.', 1.15, '#F3DCD6', '#C96B5C'),
    ]
    for label, desc, y, fill, edge in rows:
        ax.add_patch(FancyBboxPatch((4.9, y - 0.42), 5.9, 0.84,
                                    boxstyle='round,pad=0.02,rounding_size=0.1',
                                    facecolor=fill, edgecolor=edge, linewidth=1.5))
        ax.text(5.2, y, label, ha='left', va='center', fontsize=12.5,
                fontweight='bold', color=INK)
        ax.text(6.6, y, desc, ha='left', va='center', fontsize=10.5, color='#2F3F3B')
        ax.annotate('', xy=(4.85, y), xytext=(3.35, 2.7),
                    arrowprops=dict(arrowstyle='-|>', lw=1.5, color='#6A8F86'))
    ax.text(5.6, 0.42, 'Hard overrides — no stop, oversized risk, daily limit hit, major news — always mean no trade.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'setup-grading-gate.png')

def gen_getting_started_loop():
    fig, ax = new_ax(11.2, 4.3)
    ax.set_ylim(0.6, 4.3)
    ax.text(5.6, 4.0, 'The Getting-Started Loop', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    steps = [
        ('Quick Start', 'Set up in 30 min', '#E4EFEB', TEAL),
        ('30-Day Plan', 'Practice one setup', '#DCEBE6', '#2E6B5A'),
        ('50 Trades', 'Measure yourself', '#F6E7D4', AMBER),
        ('My Playbook', 'Write your rules', '#E7EFF2', BLUE),
    ]
    w, h, y0 = 2.3, 1.5, 2.15
    xs = [0.25 + i * 2.8 for i in range(4)]
    for x, (name, sub, fill, edge) in zip(xs, steps):
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=fill, edgecolor=edge, linewidth=1.6))
        ax.text(x + w/2, y0 + 0.95, name, ha='center', va='center',
                fontsize=12.5, fontweight='bold', color=INK)
        ax.text(x + w/2, y0 + 0.45, sub, ha='center', va='center',
                fontsize=9.5, color=MUTED)
    for i in range(3):
        ax.annotate('', xy=(xs[i+1] - 0.06, y0 + h/2), xytext=(xs[i] + w + 0.06, y0 + h/2),
                    arrowprops=dict(arrowstyle='-|>', lw=1.8, color=LINE))
    ax.plot([xs[3] + w/2, xs[3] + w/2], [y0, 1.4], color=LINE, lw=1.8)
    ax.plot([xs[3] + w/2, xs[0] + w/2], [1.4, 1.4], color=LINE, lw=1.8)
    ax.annotate('', xy=(xs[0] + w/2, y0 - 0.04), xytext=(xs[0] + w/2, 1.4),
                arrowprops=dict(arrowstyle='-|>', lw=1.8, color=LINE))
    ax.text(5.6, 1.0, 'Revise one rule, then repeat.', ha='center', fontsize=11,
            color=MUTED, style='italic')
    save(fig, 'getting-started-loop.png')

def gen_backtest_flow():
    flow('backtesting-basics.png', 'Backtesting: From Rules to Evidence',
         ['Define rules', 'Collect sample', 'Measure', 'Pass or fail'],
         'A backtest measures your rules, not your hopes.')

def gen_review_bands():
    fig, ax = new_ax(11.2, 3.8)
    ax.set_xlim(-0.3, 16.3); ax.set_ylim(0.9, 3.8)
    ax.text(8, 3.5, 'Scoring Your Execution (max 16)', ha='center',
            fontsize=18, fontweight='bold', color=INK)
    bands = [
        (0.0, 9.5, '0–9   C', '#F3DCD6', '#C96B5C', 'Do not repeat it'),
        (9.8, 13.6, '10–13   B', '#F6E7D4', '#C97A2B', 'Review weak points'),
        (13.9, 16.0, '14–16   A', '#DCEBE6', '#2E6B5A', 'Repeat this process'),
    ]
    y0, h = 2.1, 0.85
    ax.annotate('', xy=(16, y0 + h + 0.04), xytext=(0, y0 + h + 0.04),
                arrowprops=dict(arrowstyle='<|-', lw=1.2, color='#BBB'))
    for t in (0, 8, 16):
        ax.text(t, y0 + h + 0.3, str(t), ha='center', va='center', fontsize=9.5, color=MUTED)
    for x0, x1, label, fill, edge, desc in bands:
        ax.add_patch(Rectangle((x0, y0), x1 - x0, h, facecolor=fill,
                               edgecolor=edge, linewidth=1.5))
        ax.text((x0 + x1) / 2, y0 + h / 2, label, ha='center', va='center',
                fontsize=13, fontweight='bold', color=INK)
        ax.text((x0 + x1) / 2, y0 - 0.5, desc, ha='center', va='center',
                fontsize=10, color='#2F3F3B')
    ax.text(8, 1.1, 'Hard overrides — no stop, oversize, widened stop, revenge, no journal — force a C.',
            ha='center', fontsize=9.5, color=MUTED, style='italic')
    save(fig, 'trade-review-bands.png')

def gen_simple_trade_plan():
    card('simple-trade-plan.png','Simple Trade Plan',
         ['Context/Setup','Entry trigger','Stop loss (سفارش محافظ)','Target(s)','Position size & risk'],
         'No plan, no trade.')

def gen_leverage_risk():
    fig, ax = plt.subplots(figsize=(10.8,4.8), dpi=160)
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    labels=['1x','5x','10x']; gains=[1,5,10]; losses=[-1,-5,-10]
    x=np.arange(len(labels)); w=0.35
    ax.axhline(0,color='#888',lw=1)
    ax.bar(x-w/2,gains,width=w,color=TEAL,label='Gain if price +1%')
    ax.bar(x+w/2,losses,width=w,color=RED,label='Loss if price -1%')
    ax.set_xticks(x); ax.set_xticklabels(labels)
    ax.set_ylim(-12,12)
    ax.set_ylabel('Approx. account impact (%)')
    ax.set_title('Leverage Magnifies Gains and Losses',fontsize=16,fontweight='bold',color=INK)
    ax.legend(loc='upper left',fontsize=8)
    for spine in ['top','right']: ax.spines[spine].set_visible(False)
    ax.tick_params(length=0)
    save(fig,'leverage-risk.png')

def gen_market_vs_limit():
    fig,ax=new_ax()
    ax.text(5.4,4.45,'Market Order vs Limit Order',ha='center',fontsize=18,fontweight='bold',color=INK)
    # price ladder
    ax.add_patch(FancyBboxPatch((1.0,0.8),3.8,3.0,boxstyle='round,pad=0.02,rounding_size=0.08',facecolor='#F8EAE7',edgecolor=RED))
    ax.text(2.9,3.45,'Market Order',ha='center',fontweight='bold',color=RED)
    ax.text(2.9,2.7,'Fills now',ha='center',fontsize=11,color='#333')
    ax.text(2.9,2.2,'Gets available price',ha='center',fontsize=10,color='#333')
    ax.text(2.9,1.6,'Risk: slippage',ha='center',fontsize=10,color='#A44A3D')
    ax.add_patch(FancyBboxPatch((6.0,0.8),3.8,3.0,boxstyle='round,pad=0.02,rounding_size=0.08',facecolor='#E3F1EB',edgecolor=TEAL))
    ax.text(7.9,3.45,'Limit Order',ha='center',fontweight='bold',color=TEAL)
    ax.text(7.9,2.7,'Fills at your price or better',ha='center',fontsize=11,color='#333')
    ax.text(7.9,2.2,'You control price',ha='center',fontsize=10,color='#333')
    ax.text(7.9,1.6,'Risk: may not fill',ha='center',fontsize=10,color='#1F6A53')
    ax.text(5.4,0.35,'Choose based on urgency vs price control.',ha='center',fontsize=9.5,color=MUTED,style='italic')
    save(fig,'market-vs-limit.png')

def gen_stop_hunt_sweep():
    line_chart('stop-hunt-sweep.png','Stop Hunt / Liquidity Sweep',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0]),
        ys=np.array([2.2,2.8,2.1,2.7,2.0,1.2,1.8,2.4,2.9,3.2,3.5]),
        hlines=[(1.9,'Equal lows / stops',RED,'--')],
        points=[(5.0,1.2,'Sweep below lows',AMBER),(5.8,1.8,'Reclaim',TEAL),(7.4,2.9,'Continuation up',TEAL)],
        footer='A quick sweep can trigger stops before reversing.')

def gen_liquidity_sweep_reversal():
    line_chart('liquidity-sweep-reversal.png','Liquidity Sweep Then Reversal',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0]),
        ys=np.array([2.0,2.7,2.1,2.8,2.2,1.3,1.9,2.6,3.0,3.4,3.8]),
        hlines=[(2.0,'Liquidity below support',RED,'--')],
        points=[(5.0,1.3,'Sweep',AMBER),(6.6,2.6,'Reversal/confirm',TEAL)],
        footer='Wait for reclaim and confirmation, not the sweep itself.')

def gen_breakout_vs_fakeout():
    fig,ax=new_ax()
    ax.text(5.4,4.45,'Breakout vs Fakeout',ha='center',fontsize=18,fontweight='bold',color=INK)
    ax.plot([0.8,4.9],[2.5,2.5],color=BLUE,lw=1.8,ls='--')
    ax.plot([5.9,10.0],[2.5,2.5],color=BLUE,lw=1.8,ls='--')
    xs1=np.array([1.0,1.8,2.6,3.4,4.1]); ys1=np.array([1.6,2.3,1.7,2.4,3.2])
    ax.plot(xs1,ys1,color=TEAL,lw=2.3)
    ax.text(2.8,3.8,'Real breakout',ha='center',color=TEAL,fontweight='bold')
    ax.text(2.8,1.0,'Closes above + holds/retests',ha='center',fontsize=9,color=MUTED)
    xs2=np.array([6.1,6.9,7.7,8.5,9.3]); ys2=np.array([1.6,2.3,1.7,2.8,1.9])
    ax.plot(xs2,ys2,color=RED,lw=2.3)
    ax.text(7.8,3.8,'Fakeout',ha='center',color=RED,fontweight='bold')
    ax.text(7.8,1.0,'Wicks above, closes back inside',ha='center',fontsize=9,color=MUTED)
    save(fig,'breakout-vs-fakeout.png')

def gen_range_fakeouts():
    line_chart('range-fakeouts.png','Range Fakeouts (Both Sides)',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0]),
        ys=np.array([2.3,3.0,2.1,3.2,2.2,1.2,2.2,3.1,2.0,2.6,2.3]),
        hlines=[(3.0,'Range high',BLUE,'--'),(2.0,'Range low',BLUE,'--')],
        points=[(3.4,3.2,'Fakeout up',RED),(5.0,1.2,'Fakeout down',RED)],
        footer='Middle of range is low quality; wait for confirmed break/retest.')

def gen_support_resistance_flip():
    line_chart('support-resistance-flip.png','Support/Resistance Flip (Retest)',
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0]),
        ys=np.array([1.2,2.0,1.4,2.2,1.5,2.8,2.1,2.2,2.8,3.4,3.8]),
        hlines=[(2.2,'Old resistance → new support',BLUE,'--')],
        points=[(5.0,2.8,'Breakout',AMBER),(6.6,2.2,'Retest/flip',TEAL)],
        footer='A broken level can flip role when retested.')

# --- generic coverage for all remaining custom images ---

CHART_KEYWORDS = ['breakout','breakdown','retest','trend','range','sweep','fakeout','bounce','rejection','pullback','support','resistance','stop','target','higher','lower','double','triangle','flag','wedge','base','distribution','accumulation','liquidity','momentum','continuation','reversal','wick','sfp','trap','shift','impulse','consolidation','close-confirmation','avoid-range','equal-lows','failed','sell-','buy-','strong-bullish','weak-','tight-stop']
FLOW_KEYWORDS = ['workflow','loop','routine','path','lifecycle','process','plan-before-click','journal','checklist']


def generic_for(name: str):
    title = title_from_name(name)
    n = name.lower()
    if name in SPECIFIC:
        return
    if any(k in n for k in FLOW_KEYWORDS):
        if 'routine' in n:
            flow(name,title,['Prepare','Mark Levels','Wait for Setup','Execute by Plan','Journal/Review'], 'A routine reduces improvisation.')
        elif 'loop' in n or 'journal' in n:
            flow(name,title,['Plan','Execute','Record','Review','Improve'], 'The loop turns experience into progress.')
        elif 'workflow' in n or 'lifecycle' in n:
            flow(name,title,['Context','Setup','Entry','Manage','Review'], 'Follow the process in order.')
        elif 'path' in n:
            flow(name,title,['Basics','Risk','Psychology','Strategies','Review'], 'Progress step by step.')
        else:
            flow(name,title,['Plan','Wait','Execute','Manage','Review'])
        return
    if any(k in n for k in CHART_KEYWORDS):
        # choose a simple shape by keyword
        xs=np.array([1,1.8,2.6,3.4,4.2,5.0,5.8,6.6,7.4,8.2,9.0])
        if any(k in n for k in ['breakdown','bear','lower','sell','distribution','short','descending']):
            ys=np.array([3.8,3.2,3.5,2.8,3.0,2.4,2.6,2.0,2.2,1.5,1.2])
            pts=[(7.4,2.2,'Key move',RED)]
            hlines=[]
        elif any(k in n for k in ['range','choppy','consolidation','wait']):
            ys=np.array([2.0,2.8,2.1,2.9,2.0,2.8,2.2,2.9,2.1,2.7,2.2])
            hlines=[(2.9,'Range high',BLUE,'--'),(2.0,'Range low',BLUE,'--')]
            pts=[(9.0,2.2,'Wait/confirm',AMBER)]
        elif any(k in n for k in ['reject','sweep','fakeout','failed','trap','wick']):
            ys=np.array([1.6,2.4,1.8,2.8,2.0,3.2,2.3,1.8,1.5,1.7,1.4])
            pts=[(5.0,3.2,'Rejection/fakeout',RED),(6.6,1.8,'Result',AMBER)]
            hlines=[(3.0,'Level',BLUE,'--')]
        else:
            ys=np.array([1.2,2.0,1.4,2.4,1.8,2.9,2.3,3.1,2.7,3.7,4.0])
            pts=[(5.0,2.9,'Key point',TEAL)]
            hlines=[]
        footer='Educational diagram: wait for context and confirmation.'
        line_chart(name,title,xs,ys,hlines=hlines,points=pts,footer=footer)
        return
    # default card
    card(name,title,bullets=['Plan before acting.','Manage risk first.','Use confirmation.','Review outcomes.'], footer='Educational diagram (not financial advice).')


SPECIFIC = {
    'cover.png': gen_cover,
    'intro-roadmap.png': gen_intro_roadmap,
    'risk-reward.png': gen_risk_reward,
    'breakout-retest.png': gen_breakout_retest,
    'supply-demand.png': gen_supply_demand,
    'trading-workflow.png': gen_trading_workflow,
    'trading-journal-loop.png': gen_trading_journal_loop,
    'daily-trading-routine.png': gen_daily_routine,
    'bot-workflow.png': gen_bot_workflow,
    'trade-lifecycle.png': gen_trade_lifecycle,
    'support-resistance-zones.png': gen_support_resistance_zones,
    'stop-loss-invalidation.png': gen_stop_loss_invalidation,
    'risk-based-sizing.png': gen_risk_based_sizing,
    'position-sizing.png': gen_position_sizing,
    'capital-protection.png': gen_capital_protection,
    'security-layers.png': gen_security_layers,
    'correlated-risk.png': gen_correlated_risk,
    'costs-and-pnl.png': gen_costs_and_pnl,
    'order-book-liquidity.png': gen_order_book,
    'market-types.png': gen_market_types,
    'setup-grading-gate.png': gen_grading_gate,
    'getting-started-loop.png': gen_getting_started_loop,
    'backtesting-basics.png': gen_backtest_flow,
    'trade-review-bands.png': gen_review_bands,
    'simple-trade-plan.png': gen_simple_trade_plan,
    'leverage-risk.png': gen_leverage_risk,
    'market-vs-limit.png': gen_market_vs_limit,
    'stop-hunt-sweep.png': gen_stop_hunt_sweep,
    'liquidity-sweep-reversal.png': gen_liquidity_sweep_reversal,
    'breakout-vs-fakeout.png': gen_breakout_vs_fakeout,
    'range-fakeouts.png': gen_range_fakeouts,
    'support-resistance-flip.png': gen_support_resistance_flip,
}


def main():
    imgs = sorted([p.name for p in OUT.iterdir() if p.is_file()])
    custom = [n for n in imgs if not (n.startswith('pat-') or n.startswith('sheet-') or n.startswith('strategy-') or n.startswith('candle-'))]
    # generate specific first
    for name, fn in SPECIFIC.items():
        if name in custom:
            fn()
    # generate all others
    for name in custom:
        if name in SPECIFIC:
            continue
        generic_for(name)
    print(f'Generated {len(custom)} custom diagrams.')

if __name__ == '__main__':
    main()
