import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Anusha Vardhan", page_icon="💖", layout="wide")

st.markdown(
    """
    <style>
        html, body, .stApp { background: #030207 !important; margin: 0; }
        header, footer, #MainMenu { visibility: hidden; }
        .block-container { padding: 0 !important; max-width: 100% !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(
    """
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            html, body {
                margin: 0; padding: 0; width: 100%; height: 100%;
                overflow: hidden; background: #030207;
            }
            canvas { display: block; width: 100%; height: 100vh; }
        </style>
    </head>
    <body>
    <canvas id="scene"></canvas>
    <script>
        const canvas = document.getElementById("scene");
        const ctx = canvas.getContext("2d");
        let w, h, dpr;
        const started = performance.now();

        function resize() {
            dpr = Math.min(window.devicePixelRatio || 1, 2);
            w = window.innerWidth;
            h = window.innerHeight;
            canvas.width = w * dpr;
            canvas.height = h * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }
        window.addEventListener("resize", resize);
        resize();

        const poem = [
            "Somewhere between the ordinary days,",
            "your name became my favorite place.",
            "Not because you asked the stars to shine,",
            "but your kindness made the world feel kind.",
            "If love is made of little things,",
            "of patient words and joy they bring,",
            "then this is what I hope you know:",
            "I wish you happiness, wherever you go.",
            "And if our paths should intertwine,",
            "I'd walk beside you, one day at a time."
        ];

        const dust = Array.from({ length: 110 }, () => ({
            x: Math.random(), y: Math.random(),
            r: Math.random() * 1.4 + 0.3,
            speed: Math.random() * 0.000025 + 0.000008,
            drift: Math.random() * 0.00012 + 0.00002,
            phase: Math.random() * Math.PI * 2
        }));

        function heartPath(cx, cy, scale) {
            const path = new Path2D();
            for (let i = 0; i <= 400; i++) {
                const t = (i / 400) * Math.PI * 2;
                const x = 16 * Math.pow(Math.sin(t), 3);
                const y = 13 * Math.cos(t) - 5 * Math.cos(2*t)
                         - 2 * Math.cos(3*t) - Math.cos(4*t);
                const px = cx + x * scale;
                const py = cy - y * scale;
                if (i === 0) path.moveTo(px, py);
                else path.lineTo(px, py);
            }
            path.closePath();
            return path;
        }

        function draw(now) {
            const time = (now - started) / 1000;
            const reduced = window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches;
            const motion = reduced ? 0.25 : 1;

            const bg = ctx.createRadialGradient(
                w * 0.5, h * 0.48, 10, w * 0.5, h * 0.48,
                Math.max(w, h) * 0.72
            );
            bg.addColorStop(0, "#16091b");
            bg.addColorStop(0.55, "#08040d");
            bg.addColorStop(1, "#020105");
            ctx.fillStyle = bg;
            ctx.fillRect(0, 0, w, h);

            // Slow drifting points of light
            for (const p of dust) {
                p.y -= p.speed * motion;
                p.x += Math.sin(time * 0.4 + p.phase) * p.drift * motion;
                if (p.y < -0.02) { p.y = 1.02; p.x = Math.random(); }
                const glow = 0.18 + 0.48 *
                    (0.5 + 0.5 * Math.sin(time * 1.4 + p.phase));
                ctx.beginPath();
                ctx.arc(p.x * w, p.y * h, p.r, 0, Math.PI * 2);
                ctx.fillStyle = `rgba(255,225,249,${glow})`;
                ctx.fill();
            }

            // Gentle heading
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.font = `500 ${Math.max(11, Math.min(15, w * 0.025))}px Arial`;
            ctx.fillStyle = "rgba(255,225,248,0.72)";
            ctx.fillText("A LITTLE POEM, JUST FOR YOU", w / 2, h * 0.08);

            // Heart made from the name
            const beat = 1 + 0.012 * Math.sin(time * 2.1 * motion);
            const scale = Math.min(w * 0.76 / 32, h * 0.61 / 30) * beat;
            const cx = w / 2;
            const cy = h * 0.53;
            const heart = heartPath(cx, cy, scale);

            ctx.save();
            ctx.strokeStyle = "rgba(255,70,200,0.55)";
            ctx.lineWidth = Math.max(2, scale * 0.13);
            ctx.shadowColor = "#ff38c7";
            ctx.shadowBlur = 28;
            ctx.stroke(heart);
            ctx.restore();

            // Repeated name, softly glowing within the heart
            ctx.save();
            ctx.clip(heart);
            const nameSize = Math.max(11, Math.min(18, scale * 1.02));
            ctx.font = `700 ${nameSize}px Arial`;
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            const name = "ANUSHA VARDHAN";
            const step = ctx.measureText(name).width + nameSize * 1.3;

            for (let row = -20; row <= 20; row++) {
                const y = cy + row * nameSize * 1.5;
                const offset = (row % 2) * step * 0.48;
                for (let x = cx - w; x <= cx + w; x += step) {
                    const hue = (time * 20 + row * 9 + x / w * 75) % 360;
                    ctx.globalAlpha = 0.34 + 0.12 *
                        Math.sin(time * 1.2 + row * 0.3);
                    ctx.fillStyle = `hsl(${hue},90%,70%)`;
                    ctx.shadowColor = `hsl(${hue},100%,65%)`;
                    ctx.shadowBlur = 7;
                    ctx.fillText(name, x + offset, y);
                }
            }
            ctx.restore();

            // Moving poem: each line arrives gently, then drifts upward
            const lineDuration = 2.7;
            const pause = 4;
            const poemDuration = poem.length * lineDuration;
            const cycle = poemDuration + pause;
            const phase = time % cycle;
            const active = Math.min(
                Math.floor(phase / lineDuration), poem.length - 1
            );
            const progress = (phase % lineDuration) / lineDuration;
            const endingFade = phase > poemDuration
                ? Math.max(0, 1 - (phase - poemDuration) / pause) : 1;

            // Dark translucent panel keeps the words easy to read
            const panelW = Math.min(w * 0.94, 720);
            const panelH = Math.min(h * 0.48, 310);
            const panelY = cy - panelH / 2;

            ctx.fillStyle = "rgba(5,2,10,0.55)";
            ctx.beginPath();
            ctx.roundRect(cx - panelW / 2, panelY, panelW, panelH, 20);
            ctx.fill();

            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            const poemFont = Math.max(14, Math.min(23, w * 0.043));
            ctx.font = `500 ${poemFont}px Georgia, serif`;

            for (let i = Math.max(0, active - 3);
                 i <= Math.min(poem.length - 1, active + 1); i++) {
                const distance = i - active;
                const lineProgress = distance === 0 ? progress : 1;
                const alpha = Math.max(0, 1 - Math.abs(distance) * 0.27)
                            * endingFade
                            * Math.min(1, lineProgress * 3);
                const y = cy + distance * (poemFont * 1.65)
                        - Math.min(progress, 1) * 10;

                ctx.globalAlpha = alpha;
                ctx.fillStyle = distance === 0 ? "#fff0fb" : "#e6c6df";
                ctx.shadowColor = distance === 0
                    ? "rgba(255,75,200,0.7)" : "transparent";
                ctx.shadowBlur = distance === 0 ? 14 : 0;
                ctx.fillText(poem[i], cx, y, panelW - 28);
            }
            ctx.globalAlpha = 1;
            ctx.shadowBlur = 0;

            requestAnimationFrame(draw);
        }

        requestAnimationFrame(draw);
    </script>
    </body>
    </html>
    """,
    height=800,
    scrolling=False,
)
