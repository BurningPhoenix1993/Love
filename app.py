import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Anusha Vardhan 💖",
    page_icon="💖",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background: #000000;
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
                background: #000;
            }
            canvas {
                display: block;
                width: 100%;
                height: 100vh;
                background: #000;
            }
        </style>
    </head>
    <body>
        <canvas id="loveCanvas"></canvas>

        <script>
            const canvas = document.getElementById("loveCanvas");
            const ctx = canvas.getContext("2d");

            let width = 0;
            let height = 0;
            let dpr = 1;

            function resizeCanvas() {
                dpr = Math.min(window.devicePixelRatio || 1, 2);
                width = window.innerWidth;
                height = window.innerHeight;
                canvas.width = width * dpr;
                canvas.height = height * dpr;
                ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            }

            window.addEventListener("resize", resizeCanvas);
            resizeCanvas();

            function makeHeartPath(cx, cy, scale) {
                const path = new Path2D();
                const points = 360;

                for (let i = 0; i <= points; i++) {
                    const t = (i / points) * Math.PI * 2;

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

            const stars = Array.from({ length: 85 }, () => ({
                x: Math.random(),
                y: Math.random(),
                size: Math.random() * 1.8 + 0.4,
                phase: Math.random() * Math.PI * 2
            }));

            function draw(time) {
                const t = time * 0.001;
                ctx.clearRect(0, 0, width, height);
                ctx.fillStyle = "#000";
                ctx.fillRect(0, 0, width, height);

                // Twinkling background stars
                for (const star of stars) {
                    const alpha = 0.25 + 0.65 * (0.5 + 0.5 * Math.sin(t * 1.7 + star.phase));
                    ctx.beginPath();
                    ctx.arc(star.x * width, star.y * height, star.size, 0, Math.PI * 2);
                    ctx.fillStyle = `rgba(255,255,255,${alpha})`;
                    ctx.fill();
                }

                // Heading
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                ctx.font = `700 ${Math.max(20, Math.min(34, width * 0.055))}px Arial, sans-serif`;
                ctx.shadowColor = "#ff4fd8";
                ctx.shadowBlur = 20;
                ctx.fillStyle = "#fff";
                ctx.fillText("MADE WITH LOVE BY TARUN KUMAR", width / 2, height * 0.085);
                ctx.shadowBlur = 0;

                const pulse = 1 + 0.025 * Math.sin(t * 2.4);
                const scale = Math.min(width * 0.78 / 32, height * 0.63 / 30) * pulse;
                const cx = width / 2;
                const cy = height * 0.55;
                const heart = makeHeartPath(cx, cy, scale);

                // Colorful typography clipped to the heart
                ctx.save();
                ctx.clip(heart);

                const fontSize = Math.max(12, Math.min(21, scale * 1.12));
                ctx.font = `900 ${fontSize}px Arial, sans-serif`;
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";

                const phrase = "ANUSHA VARDHAN";
                const phraseWidth = ctx.measureText(phrase).width + fontSize * 1.25;
                const rowGap = fontSize * 1.42;

                for (let row = -19; row <= 19; row++) {
                    const y = cy + row * rowGap;
                    const offset = (row % 2) * phraseWidth * 0.48;

                    for (
                        let x = cx - width;
                        x <= cx + width;
                        x += phraseWidth
                    ) {
                        const textX = x + offset;
                        const hue = (t * 65 + row * 13 + (textX / width) * 90) % 360;

                        ctx.fillStyle = `hsl(${hue}, 100%, 66%)`;
                        ctx.shadowColor = `hsl(${hue}, 100%, 60%)`;
                        ctx.shadowBlur = 11;
                        ctx.fillText(phrase, textX, y);
                    }
                }

                ctx.restore();

                // Glowing heart outline
                ctx.save();
                ctx.strokeStyle = `hsl(${(t * 70) % 360}, 100%, 72%)`;
                ctx.lineWidth = Math.max(2, scale * 0.12);
                ctx.shadowColor = "#ff38c7";
                ctx.shadowBlur = 28;
                ctx.stroke(heart);
                ctx.restore();

                // Small floating sparkles around the heart
                for (let i = 0; i < 12; i++) {
                    const angle = t * 0.55 + i * (Math.PI * 2 / 12);
                    const radius = Math.min(width, height) * 0.39;
                    const x = cx + Math.cos(angle) * radius;
                    const y = cy + Math.sin(angle) * radius * 0.72;
                    const hue = (t * 80 + i * 30) % 360;

                    ctx.beginPath();
                    ctx.arc(x, y, 2 + 1.5 * Math.sin(t * 3 + i), 0, Math.PI * 2);
                    ctx.fillStyle = `hsl(${hue}, 100%, 75%)`;
                    ctx.shadowColor = `hsl(${hue}, 100%, 60%)`;
                    ctx.shadowBlur = 15;
                    ctx.fill();
                    ctx.shadowBlur = 0;
                }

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
