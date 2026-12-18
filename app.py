import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Anusha Vardhan",
    page_icon="💖",
    layout="wide",
)

st.markdown(
    """
    <style>
        html, body, .stApp {
            background: #030207 !important;
            margin: 0;
        }
        header, footer, #MainMenu {
            visibility: hidden;
        }
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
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
                margin: 0;
                padding: 0;
                width: 100%;
                height: 100%;
                overflow: hidden;
                background: #030207;
            }
            canvas {
                display: block;
                width: 100%;
                height: 100vh;
            }
        </style>
    </head>
    <body>
        <canvas id="scene"></canvas>

        <script>
            const canvas = document.getElementById("scene");
            const ctx = canvas.getContext("2d");

            let w = 0;
            let h = 0;
            let dpr = 1;
            const startTime = performance.now();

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

            // Background specks and softly glowing particles
            const dust = Array.from({ length: 115 }, () => ({
                x: Math.random(),
                y: Math.random(),
                r: Math.random() * 1.5 + 0.25,
                speed: Math.random() * 0.000035 + 0.000008,
                drift: Math.random() * 0.00015 + 0.00003,
                phase: Math.random() * Math.PI * 2
            }));

            function heartPath(cx, cy, scale) {
                const path = new Path2D();
                const steps = 400;

                for (let i = 0; i <= steps; i++) {
                    const t = (i / steps) * Math.PI * 2;
                    const x = 16 * Math.pow(Math.sin(t), 3);
                    const y =
                        13 * Math.cos(t)
                        - 5 * Math.cos(2 * t)
                        - 2 * Math.cos(3 * t)
                        - Math.cos(4 * t);

                    const px = cx + x * scale;
                    const py = cy - y * scale;

                    if (i === 0) {
                        path.moveTo(px, py);
                    } else {
                        path.lineTo(px, py);
                    }
                }

                path.closePath();
                return path;
            }

            function draw(now) {
                const time = (now - startTime) / 1000;
                const reducedMotion = window.matchMedia(
                    "(prefers-reduced-motion: reduce)"
                ).matches;
                const motion = reducedMotion ? 0.25 : 1;

                ctx.clearRect(0, 0, w, h);

                // Deep black background with a gentle colored atmosphere
                const bg = ctx.createRadialGradient(
                    w * 0.5, h * 0.48, 10,
                    w * 0.5, h * 0.48, Math.max(w, h) * 0.72
                );
                bg.addColorStop(0, "#100817");
                bg.addColorStop(0.52, "#07040d");
                bg.addColorStop(1, "#020105");
                ctx.fillStyle = bg;
                ctx.fillRect(0, 0, w, h);

                // Fine floating particles
                for (const p of dust) {
                    p.y -= p.speed * motion;
                    p.x += Math.sin(time * 0.35 + p.phase) * p.drift * motion;

                    if (p.y < -0.02) {
                        p.y = 1.02;
                        p.x = Math.random();
                    }
                    if (p.x < 0) p.x = 1;
                    if (p.x > 1) p.x = 0;

                    const twinkle = 0.18 + 0.55 *
                        (0.5 + 0.5 * Math.sin(time * 1.5 + p.phase));

                    ctx.beginPath();
                    ctx.arc(p.x * w, p.y * h, p.r, 0, Math.PI * 2);
                    ctx.fillStyle = `rgba(255, 220, 247, ${twinkle})`;
                    ctx.fill();
                }

                // Quiet heading
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                ctx.font = `500 ${Math.max(11, Math.min(15, w * 0.025))}px Arial, sans-serif`;
                ctx.letterSpacing = "4px";
                ctx.fillStyle = "rgba(255, 224, 248, 0.78)";
                ctx.fillText("CREATED BY TARUN KUMAR", w / 2, h * 0.085);
                ctx.letterSpacing = "0px";

                // Heart dimensions and gentle heartbeat
                const beat = 1 + 0.014 * Math.sin(time * 2.2 * motion);
                const scale = Math.min(w * 0.76 / 32, h * 0.61 / 30) * beat;
                const cx = w / 2;
                const cy = h * 0.53;
                const heart = heartPath(cx, cy, scale);

                // Soft glow behind the heart
                ctx.save();
                ctx.shadowColor = "rgba(255, 42, 190, 0.55)";
                ctx.shadowBlur = Math.min(48, scale * 2.3);
                ctx.strokeStyle = "rgba(255, 72, 205, 0.35)";
                ctx.lineWidth = Math.max(1.5, scale * 0.12);
                ctx.stroke(heart);
                ctx.restore();

                // Name typography, clipped precisely to the heart
                ctx.save();
                ctx.clip(heart);

                const fontSize = Math.max(11, Math.min(19, scale * 1.05));
                ctx.font = `700 ${fontSize}px Arial, sans-serif`;
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";

                const name = "ANUSHA VARDHAN";
                const spacing = ctx.measureText(name).width + fontSize * 1.25;
                const rowGap = fontSize * 1.48;
                const reveal = Math.min(1, time / 2.2);

                for (let row = -20; row <= 20; row++) {
                    const y = cy + row * rowGap;
                    const stagger = (row % 2) * spacing * 0.48;

                    for (let x = cx - w; x <= cx + w; x += spacing) {
                        const textX = x + stagger;
                        const hue = (
                            time * 23 + row * 8 + (textX / w) * 70
                        ) % 360;
                        const shimmer = 0.78 + 0.22 *
                            Math.sin(time * 1.5 - row * 0.23 + textX * 0.006);

                        ctx.globalAlpha = reveal * shimmer;
                        ctx.fillStyle = `hsl(${hue}, 90%, 69%)`;
                        ctx.shadowColor = `hsla(${hue}, 100%, 65%, 0.7)`;
                        ctx.shadowBlur = 7;
                        ctx.fillText(name, textX, y);
                    }
                }

                // A slow, soft light sweep across the heart
                const sweepX =
                    cx - scale * 20 + ((time * 25 * motion) % (scale * 40));
                const sweep = ctx.createLinearGradient(
                    sweepX - scale * 3, cy,
                    sweepX + scale * 3, cy
                );
                sweep.addColorStop(0, "rgba(255,255,255,0)");
                sweep.addColorStop(0.5, "rgba(255,240,255,0.12)");
                sweep.addColorStop(1, "rgba(255,255,255,0)");
                ctx.globalAlpha = 1;
                ctx.fillStyle = sweep;
                ctx.fillRect(cx - scale * 20, cy - scale * 19, scale * 40, scale * 38);
                ctx.restore();

                // Fine luminous outline
                ctx.save();
                const outlineHue = (time * 24) % 360;
                ctx.strokeStyle = `hsla(${outlineHue}, 95%, 78%, 0.8)`;
                ctx.lineWidth = Math.max(1.4, scale * 0.075);
                ctx.shadowColor = `hsla(${outlineHue}, 100%, 65%, 0.9)`;
                ctx.shadowBlur = 14;
                ctx.stroke(heart);
                ctx.restore();

                // Small, slow-moving glints orbit outside the heart
                for (let i = 0; i < 9; i++) {
                    const angle =
                        time * 0.18 * motion + i * (Math.PI * 2 / 9);
                    const radius = Math.min(w, h) * 0.39;
                    const x = cx + Math.cos(angle) * radius;
                    const y = cy + Math.sin(angle) * radius * 0.64;
                    const hue = (time * 20 + i * 38) % 360;
                    const alpha = 0.45 + 0.4 * Math.sin(time * 1.8 + i);

                    ctx.beginPath();
                    ctx.arc(x, y, 1.2 + Math.max(0, alpha), 0, Math.PI * 2);
                    ctx.fillStyle = `hsla(${hue}, 100%, 82%, ${alpha})`;
                    ctx.shadowColor = `hsla(${hue}, 100%, 70%, 0.8)`;
                    ctx.shadowBlur = 12;
                    ctx.fill();
                    ctx.shadowBlur = 0;
                }

                // Slowly scrolling line beneath the heart
                ctx.save();

                const message =
                    "Anusha, I can’t imagine my life without you. I want you in every breath I take";
                ctx.font = `italic ${Math.max(13, Math.min(17, w * 0.035))}px Georgia, serif`;
                ctx.textAlign = "left";
                ctx.textBaseline = "middle";

                const gap = 90;
                const textWidth = ctx.measureText(message).width;
                const offset = (time * 22) % (textWidth + gap);
                const lineY = Math.min(
                    h - 28,
                    Math.max(cy + scale * 18.5, h * 0.94)
                );

                ctx.fillStyle = "rgba(255, 220, 245, 0.9)";
                ctx.shadowColor = "#ff63cf";
                ctx.shadowBlur = 10;

                for (let x = -offset; x < w; x += textWidth + gap) {
                    ctx.fillText(message, x, lineY);
                }

                ctx.restore();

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
