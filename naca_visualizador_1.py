import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.widgets import Slider

plt.rcParams.update({
    'figure.facecolor':  '#05080f',
    'axes.facecolor':    '#0a0e1a',
    'axes.edgecolor':    '#1a2035',
    'axes.labelcolor':   '#c8d6ef',
    'text.color':        '#c8d6ef',
    'xtick.color':       '#4a5568',
    'ytick.color':       '#4a5568',
    'grid.color':        '#0d1220',
    'grid.linewidth':    0.5,
    'axes.grid':         True,
    'font.family':       'monospace',
    'font.size':         9,
})

RHO, MU, SPD = 1.225, 1.81e-5, 343.0

def naca0012(t):
    t = np.clip(np.atleast_1d(np.float64(t)), 1e-6, 1.0)
    return 5*0.12*(0.2969*np.sqrt(t) - 0.126*t - 0.3516*t**2
                   + 0.2843*t**3 - 0.1015*t**4)

def get_airfoil(aoa_deg, chord=1.0):
    t   = np.linspace(0, 1, 300)
    yu  = naca0012(t);  yl = -yu
    rad = np.radians(aoa_deg)
    def rot(x, y):
        return x*np.cos(rad)-y*np.sin(rad), x*np.sin(rad)+y*np.cos(rad)
    xu_r, yu_r = rot(t*chord,  yu*chord)
    xl_r, yl_r = rot(t*chord,  yl*chord)
    return xu_r, yu_r, xl_r, yl_r, t

def calc_stats(aoa, vel, chord, freq, thick):
    Re  = (RHO*vel*chord)/MU
    Ma  = vel/SPD
    spl = min(141, 132 - 10*np.log10(freq/1000+1) + 1.8*aoa
              + 20*np.log10(vel/40) + 5*np.log10(Re/5e5+1) + 15*(thick/0.005))
    regime = 'laminar' if Re<3e5 else ('transición' if Re<1e6 else 'turbulento')
    return Re, Ma, spl, regime

# ── Figura ───────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(15, 8.5), facecolor='#05080f')
fig.canvas.manager.set_window_title('NACA 0012 — Visualizador Aerodinámico')

gs = gridspec.GridSpec(2, 2, figure=fig,
                       left=0.21, right=0.97,
                       top=0.92, bottom=0.30,
                       wspace=0.32, hspace=0.42)

ax_prof = fig.add_subplot(gs[0, 0])
ax_flow = fig.add_subplot(gs[0, 1])
ax_vort = fig.add_subplot(gs[1, 0])
ax_spl  = fig.add_subplot(gs[1, 1])

# Colorbars fijos — se crean una vez y se actualizan
# Necesitamos axes de colorbar dedicados
from mpl_toolkits.axes_grid1 import make_axes_locatable

div_flow = make_axes_locatable(ax_flow)
cax_flow = div_flow.append_axes('right', size='4%', pad=0.05)

div_vort = make_axes_locatable(ax_vort)
cax_vort = div_vort.append_axes('right', size='4%', pad=0.05)

div_spl = make_axes_locatable(ax_spl)
cax_spl = div_spl.append_axes('right', size='4%', pad=0.05)

for ax in [cax_flow, cax_vort, cax_spl]:
    ax.set_facecolor('#0a0e1a')

# ── Sliders ──────────────────────────────────────────────────────────────────
def mk_slider(left, bot, label, vmin, vmax, vinit):
    axs = fig.add_axes([left, bot, 0.14, 0.018], facecolor='#0a0e1a')
    s = Slider(axs, label, vmin, vmax, valinit=vinit,
               color='#1a2035', initcolor='#4d9fff',
               track_color='#0d1220',
               handle_style={'facecolor':'#4d9fff','size':8})
    s.label.set_color('#7a8aaa');   s.label.set_fontsize(8)
    s.valtext.set_color('#4d9fff'); s.valtext.set_fontsize(8)
    return s

s_aoa   = mk_slider(0.22, 0.23, 'ángulo α (°)',   -2,    25,    5.0)
s_vel   = mk_slider(0.22, 0.20, 'velocidad (m/s)', 20,    71,   40.0)
s_chord = mk_slider(0.22, 0.17, 'cuerda c (m)',    0.025, 0.22,  0.15)
s_freq  = mk_slider(0.22, 0.14, 'frecuencia (Hz)', 200,   12500, 1000.0)
s_thick = mk_slider(0.22, 0.11, 'espesor δ* (m)',  0.0001,0.01,  0.002)

fig.text(0.22, 0.253, 'controles', color='#4a5568', fontsize=8, fontfamily='monospace')

# ── Panel de estado ──────────────────────────────────────────────────────────
ax_info = fig.add_axes([0.01, 0.08, 0.185, 0.86], facecolor='#0a0e1a')
ax_info.set_xticks([]); ax_info.set_yticks([])
for sp in ax_info.spines.values(): sp.set_edgecolor('#1a2035')

fig.text(0.018, 0.905, 'NACA 0012',             color='#ffffff', fontsize=13, fontweight='bold', fontfamily='monospace')
fig.text(0.018, 0.880, 'Visualizador aerodinámico', color='#4a5568', fontsize=7.5, fontfamily='monospace')
fig.text(0.018, 0.858, '─'*23,                  color='#1a2035', fontsize=8)

lbl_re    = fig.text(0.018, 0.832, 'Re  = —',   color='#4dffb4', fontsize=8.5, fontfamily='monospace')
lbl_ma    = fig.text(0.018, 0.812, 'Ma  = —',   color='#4dffb4', fontsize=8.5, fontfamily='monospace')
lbl_ratio = fig.text(0.018, 0.792, 'δ*/c= —',   color='#4dffb4', fontsize=8.5, fontfamily='monospace')
fig.text(0.018, 0.770, '─'*23,                  color='#1a2035', fontsize=8)
fig.text(0.018, 0.750, 'SPL estimado',           color='#7a8aaa', fontsize=8,   fontfamily='monospace')
lbl_spl   = fig.text(0.018, 0.720, '—  dB',     color='#ff4d6d', fontsize=16, fontweight='bold', fontfamily='monospace')
lbl_reg   = fig.text(0.018, 0.700, '—',         color='#4dffb4', fontsize=8,   fontfamily='monospace')

fig.text(0.018, 0.675, '─'*23,                  color='#1a2035', fontsize=8)
fig.text(0.018, 0.655, 'parámetros',             color='#4a5568', fontsize=8,   fontfamily='monospace')
lbl_params = fig.text(0.018, 0.585, '',          color='#c8d6ef', fontsize=8,   fontfamily='monospace')

fig.text(0.018, 0.555, '─'*23,                  color='#1a2035', fontsize=8)
fig.text(0.018, 0.535, 'física',                 color='#4a5568', fontsize=8,   fontfamily='monospace')
fig.text(0.018, 0.515, 'Re = ρ·v·c / μ',        color='#7a8aaa', fontsize=7.5, fontfamily='monospace')
fig.text(0.018, 0.497, 'Ma = v / c_sound',       color='#7a8aaa', fontsize=7.5, fontfamily='monospace')
fig.text(0.018, 0.479, 'SPL: modelo BPM',        color='#7a8aaa', fontsize=7.5, fontfamily='monospace')

fig.text(0.018, 0.455, '─'*23,                  color='#1a2035', fontsize=8)
fig.text(0.018, 0.435, 'dataset',                color='#4a5568', fontsize=8,   fontfamily='monospace')
fig.text(0.018, 0.417, 'NASA RP-1218 (1989)',    color='#7a8aaa', fontsize=7.5, fontfamily='monospace')
fig.text(0.018, 0.399, 'Brooks, Pope & Marcolini',color='#7a8aaa',fontsize=7.5, fontfamily='monospace')
fig.text(0.018, 0.381, 'UCI ML Repository',      color='#7a8aaa', fontsize=7.5, fontfamily='monospace')

# ── Draws ────────────────────────────────────────────────────────────────────
def draw_profile(ax, aoa, chord, thick):
    ax.cla()
    ax.set_facecolor('#0a0e1a')
    ax.set_title('perfil NACA 0012 · capa límite', color='#4d9fff', fontsize=9, pad=4)
    xu, yu, xl, yl, t = get_airfoil(aoa, chord)

    for yoff in np.linspace(-0.28*chord, 0.28*chord, 9):
        x_s = np.linspace(-0.15*chord, 1.3*chord, 180)
        defl = aoa/220 * np.exp(-((x_s-0.3*chord)**2)/(0.08*chord)**2)
        y_s  = yoff + np.cumsum(defl)*(x_s[1]-x_s[0])
        ax.plot(x_s, y_s, color='#4d9fff', alpha=0.07, lw=0.7)

    bls    = 1 + (thick/0.002)*0.7
    bl_off = 0.025*bls*chord
    ax.fill_between(xu, yu, yu + bl_off*(0.25+t*0.75), alpha=0.13, color='#4d9fff')
    ax.plot(xu, yu + bl_off*(0.25+t*0.75), '--', color='#4d9fff', alpha=0.4, lw=0.8)

    ax.fill(np.concatenate([xu, xl[::-1]]),
            np.concatenate([yu, yl[::-1]]),
            color='#1d3560', alpha=0.95, zorder=5)
    ax.plot(xu, yu, color='#4d9fff', lw=1.4, zorder=6)
    ax.plot(xl, yl, color='#4d9fff', lw=1.4, zorder=6)

    if aoa > 7:
        nv = int((aoa-6)/2.5)
        for v in range(nv):
            cx = (0.87 + v*0.13)*chord
            cy = naca0012(0.87)*chord*0.85 + v*0.05*chord
            rv = chord*0.03*(nv-v)
            for r in range(3, -1, -1):
                c = plt.Circle((cx, cy), rv*(4-r)/4, color='#ff4d6d',
                               fill=False, alpha=0.55-r*0.11, lw=0.9, zorder=7)
                ax.add_patch(c)
        ax.text(0.87*chord, naca0012(0.87)*chord+bl_off*2+0.015*chord,
                'separación', color='#ff4d6d', fontsize=7)

    ax.axhline(0, color='white', alpha=0.05, lw=0.6, linestyle='--')
    ax.set_xlim(-0.08*chord, 1.15*chord)
    ax.set_ylim(-0.22*chord, 0.22*chord)
    ax.set_xlabel('x [m]', fontsize=8); ax.set_ylabel('y [m]', fontsize=8)
    ax.set_aspect('equal')


def draw_flow(ax, cax, aoa, chord):
    ax.cla(); cax.cla()
    ax.set_facecolor('#0a0e1a')
    ax.set_title('campo de presión', color='#4d9fff', fontsize=9, pad=4)

    N   = 90
    x_g = np.linspace(-0.2*chord, 1.4*chord, N)
    y_g = np.linspace(-0.4*chord, 0.4*chord, N)
    X, Y = np.meshgrid(x_g, y_g)
    rad  = np.radians(aoa)
    Xn   = (X*np.cos(-rad) - Y*np.sin(-rad)) / chord
    Yn   = (X*np.sin(-rad) + Y*np.cos(-rad)) / chord

    r2   = (Xn-0.25)**2 + Yn**2
    lift = aoa/25.0
    P    = (1.2/(1+r2*7)
            + np.where(Yn<0, -0.5*lift*np.exp(-(Xn-.3)**2*6-Yn**2*25), 0)
            + np.where(Xn>0.95, -0.4*np.exp(-(Xn-1.3)**2*4-Yn**2*15), 0))

    on     = (Xn>=0)&(Xn<=1)&(np.abs(Yn)<=naca0012(np.clip(Xn,1e-6,1))*1.05)
    P_plot = np.where(on, np.nan, P)

    cf = ax.contourf(X, Y, P_plot, levels=40, cmap='RdBu_r', alpha=0.92)
    fig.colorbar(cf, cax=cax, label='presión relativa')
    cax.yaxis.label.set_color('#7a8aaa'); cax.tick_params(colors='#4a5568', labelsize=7)

    xu, yu, xl, yl, _ = get_airfoil(aoa, chord)
    U = np.ones_like(X)*0.4
    V = -(P - np.nanmean(P_plot))*0.08
    ax.streamplot(x_g, y_g, U, V, color='white', density=0.9,
                  linewidth=0.5, arrowsize=0.5, broken_streamlines=False)
    ax.fill(np.concatenate([xu, xl[::-1]]),
            np.concatenate([yu, yl[::-1]]),
            color='#c8d6ef', alpha=0.92, zorder=5)
    ax.set_xlim(-0.1*chord, 1.3*chord)
    ax.set_ylim(-0.35*chord, 0.35*chord)
    ax.set_xlabel('x [m]', fontsize=8); ax.set_ylabel('y [m]', fontsize=8)


def draw_vortex(ax, cax, aoa, chord, Re):
    ax.cla(); cax.cla()
    ax.set_facecolor('#0a0e1a')
    ax.set_title('vorticidad · vórtices TBL-TE', color='#4d9fff', fontsize=9, pad=4)

    N   = 90
    x_g = np.linspace(-0.15*chord, 1.7*chord, N)
    y_g = np.linspace(-0.35*chord, 0.35*chord, N)
    X, Y = np.meshgrid(x_g, y_g)

    nv    = max(2, int(2+aoa/3.5))
    Omega = np.zeros_like(X)
    for i in range(nv):
        vx = (0.93+i*0.20+(i%2)*0.07)*chord
        vy = ((1 if i%2 else -1)*0.06*(1+i*0.25))*chord
        vs = (0.014+i*0.014)*chord
        st = (1 if i%2 else -1)*(Re/5e5)*1.5*(1-i*0.08)
        Omega += st*np.exp(-((X-vx)**2+(Y-vy)**2)/(2*vs**2))

    rad = np.radians(aoa)
    Xn  = (X*np.cos(-rad)-Y*np.sin(-rad))/chord
    Yn  = (X*np.sin(-rad)+Y*np.cos(-rad))/chord
    on  = (Xn>=0)&(Xn<=1)&(np.abs(Yn)<=naca0012(np.clip(Xn,1e-6,1))*1.05)
    Omega_plot = np.where(on, np.nan, Omega)

    vmax_v = max(1.0, np.nanpercentile(np.abs(Omega_plot), 98))
    cf = ax.contourf(X, Y, Omega_plot, levels=40,
                     cmap='bwr', vmin=-vmax_v, vmax=vmax_v, alpha=0.92)
    fig.colorbar(cf, cax=cax, label='vorticidad ω')
    cax.yaxis.label.set_color('#7a8aaa'); cax.tick_params(colors='#4a5568', labelsize=7)

    xu, yu, xl, yl, _ = get_airfoil(aoa, chord)
    ax.fill(np.concatenate([xu, xl[::-1]]),
            np.concatenate([yu, yl[::-1]]),
            color='#c8d6ef', alpha=0.92, zorder=5)
    for i in range(nv):
        vx = (0.93+i*0.20+(i%2)*0.07)*chord
        vy = ((1 if i%2 else -1)*0.06*(1+i*0.25))*chord
        col = '#ff5050' if i%2 else '#5090ff'
        for r in range(3, -1, -1):
            c = plt.Circle((vx,vy),(0.014+i*0.014)*chord*(4-r)*0.8,
                           color=col, fill=False, alpha=0.55-r*0.11, lw=0.9, zorder=6)
            ax.add_patch(c)
    ax.set_xlim(-0.08*chord, 1.6*chord)
    ax.set_ylim(-0.3*chord,  0.3*chord)
    ax.set_xlabel('x [m]', fontsize=8); ax.set_ylabel('y [m]', fontsize=8)


def draw_spl_map(ax, cax, aoa, vel, freq, thick, Re):
    ax.cla(); cax.cla()
    ax.set_facecolor('#0a0e1a')
    ax.set_title('mapa SPL  (α × Reynolds)', color='#4d9fff', fontsize=9, pad=4)

    A_r = np.linspace(-2,  25, 110)
    R_r = np.linspace(5e4, 3e6, 110)
    A, R = np.meshgrid(A_r, R_r)
    SPL  = np.minimum(141,
           132 - 10*np.log10(freq/1000+1) + 1.8*A
           + 20*np.log10(vel/40) + 5*np.log10(R/5e5+1) + 15*(thick/0.005))

    cf = ax.contourf(A, R, SPL, levels=40, cmap='magma')
    ax.contour(A, R, SPL, levels=8, colors='white', linewidths=0.3, alpha=0.18)
    fig.colorbar(cf, cax=cax, label='SPL (dB)')
    cax.yaxis.label.set_color('#7a8aaa'); cax.tick_params(colors='#4a5568', labelsize=7)

    ax.axvline(aoa, color='#4dffb4', lw=1.2, linestyle='--', alpha=0.8)
    ax.axhline(Re,  color='#4dffb4', lw=1.2, linestyle='--', alpha=0.8)
    ax.plot(aoa, Re, 'o', color='#4dffb4', ms=7, zorder=5)
    spl_c = min(141, 132-10*np.log10(freq/1000+1)+1.8*aoa
                +20*np.log10(vel/40)+5*np.log10(Re/5e5+1)+15*(thick/0.005))
    ax.annotate(f'SPL={spl_c:.1f} dB', xy=(aoa,Re),
                xytext=(aoa+2, Re+2e5), color='#4dffb4', fontsize=7,
                arrowprops=dict(arrowstyle='->', color='#4dffb4', lw=0.8))
    ax.set_xlabel('ángulo de ataque α (°)', fontsize=8)
    ax.set_ylabel('Reynolds', fontsize=8)


# ── Update central ───────────────────────────────────────────────────────────
def update(_=None):
    aoa   = s_aoa.val
    vel   = s_vel.val
    chord = s_chord.val
    freq  = s_freq.val
    thick = s_thick.val
    Re, Ma, spl, regime = calc_stats(aoa, vel, chord, freq, thick)

    lbl_re.set_text(f'Re  = {Re/1e5:.2f}×10⁵')
    lbl_ma.set_text(f'Ma  = {Ma:.3f}')
    lbl_ratio.set_text(f'δ*/c= {thick/chord*100:.2f}%')
    lbl_spl.set_text(f'{spl:.1f}  dB')
    colors_reg = {'laminar':'#4dffb4','transición':'#ffc107','turbulento':'#ff4d6d'}
    lbl_reg.set_text(f'régimen: {regime}')
    lbl_reg.set_color(colors_reg[regime])
    lbl_params.set_text(f'α    = {aoa:.1f}°\nv    = {vel:.0f} m/s\nc    = {chord:.3f} m\nf    = {freq:.0f} Hz\nδ*  = {thick:.4f} m')

    draw_profile(ax_prof, aoa, chord, thick)
    draw_flow(ax_flow, cax_flow, aoa, chord)
    draw_vortex(ax_vort, cax_vort, aoa, chord, Re)
    draw_spl_map(ax_spl, cax_spl, aoa, vel, freq, thick, Re)
    fig.canvas.draw_idle()

for s in [s_aoa, s_vel, s_chord, s_freq, s_thick]:
    s.on_changed(update)

update()

plt.suptitle('NACA 0012 — Visualizador Aerodinámico Interactivo',
             color='#4d9fff', fontsize=11, fontweight='bold', y=0.99)
plt.show()
