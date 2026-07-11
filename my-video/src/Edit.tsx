import {
  AbsoluteFill,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  Easing,
} from "remotion";

const BRAND = "#D97757";
const BG = "#141414";

const INTRO_FRAMES = 75;
const WIPE_START = 55; // video starts underneath the intro before the wipe finishes
const VIDEO_FRAMES = 445;
const VIDEO_START = WIPE_START;
const OUTRO_START = VIDEO_START + VIDEO_FRAMES;
const OUTRO_FRAMES = 90;
export const TOTAL_FRAMES = OUTRO_START + OUTRO_FRAMES;

const Chip: React.FC<{ from: number; duration: number; children: React.ReactNode; y: number }> = ({
  from,
  duration,
  children,
  y,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - from;
  if (local < 0 || local > duration) return null;

  const enter = spring({ frame: local, fps, config: { damping: 14, mass: 0.6 } });
  const exit = interpolate(local, [duration - 12, duration], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const translateY = interpolate(enter, [0, 1], [40, 0]);

  return (
    <div
      style={{
        position: "absolute",
        left: "50%",
        top: y,
        transform: `translate(-50%, ${translateY}px)`,
        opacity: enter * exit,
        background: "rgba(20,20,20,0.82)",
        border: `1.5px solid ${BRAND}`,
        color: "white",
        fontFamily: "sans-serif",
        fontWeight: 700,
        fontSize: 34,
        padding: "14px 28px",
        borderRadius: 999,
        whiteSpace: "nowrap",
        boxShadow: "0 6px 24px rgba(0,0,0,0.4)",
      }}
    >
      {children}
    </div>
  );
};

const Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const titleSpring = spring({ frame: frame - 8, fps, config: { damping: 12, mass: 0.7 } });
  const titleScale = interpolate(titleSpring, [0, 1], [0.6, 1]);
  const titleOpacity = interpolate(frame, [8, 24], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  const subOpacity = interpolate(frame, [28, 42], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const subY = interpolate(frame, [28, 42], [20, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  // Circular wipe that reveals the video sequence starting to play underneath.
  const wipeProgress = interpolate(frame, [WIPE_START - 15, INTRO_FRAMES], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.cubic),
  });
  const circleSize = interpolate(wipeProgress, [0, 1], [2600, 0]);

  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at 50% 40%, #262626 0%, ${BG} 70%)`,
        clipPath: `circle(${circleSize}px at 50% 50%)`,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div
        style={{
          fontFamily: "sans-serif",
          fontSize: 42,
          letterSpacing: 10,
          color: BRAND,
          fontWeight: 700,
          opacity: titleOpacity,
          marginBottom: 10,
        }}
      >
        EDITADO CON
      </div>
      <div
        style={{
          fontFamily: "sans-serif",
          fontSize: 130,
          fontWeight: 900,
          color: "white",
          opacity: titleOpacity,
          transform: `scale(${titleScale})`,
          letterSpacing: 4,
        }}
      >
        CLAUDE
      </div>
      <div
        style={{
          fontFamily: "sans-serif",
          fontSize: 32,
          color: "#bbbbbb",
          opacity: subOpacity,
          transform: `translateY(${subY}px)`,
          marginTop: 24,
          textAlign: "center",
          maxWidth: 700,
        }}
      >
        de video crudo a contenido listo, en segundos
      </div>
    </AbsoluteFill>
  );
};

const EditedVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const scale = interpolate(frame, [0, VIDEO_FRAMES], [1, 1.08], {
    extrapolateRight: "clamp",
  });

  const badgeOpacity = interpolate(frame, [10, 25], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const pulse = 0.6 + 0.4 * Math.sin(frame / 6);

  const progress = interpolate(frame, [0, VIDEO_FRAMES], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const introOutro = interpolate(
    frame,
    [0, 15, VIDEO_FRAMES - 15, VIDEO_FRAMES],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  return (
    <AbsoluteFill style={{ background: "black", overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          transform: `scale(${scale})`,
          filter: "contrast(1.12) saturate(1.3) brightness(1.03)",
        }}
      >
        <OffthreadVideo
          src={staticFile("clip.mp4")}
          volume={(f) =>
            interpolate(f, [0, 15, VIDEO_FRAMES - 15, VIDEO_FRAMES], [0, 1, 1, 0], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
            })
          }
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </div>

      {/* vignette */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)",
        }}
      />

      {/* top brand badge */}
      <div
        style={{
          position: "absolute",
          top: 70,
          left: 40,
          display: "flex",
          alignItems: "center",
          gap: 12,
          opacity: badgeOpacity * introOutro,
          background: "rgba(0,0,0,0.5)",
          padding: "12px 22px",
          borderRadius: 999,
          border: `1.5px solid ${BRAND}`,
        }}
      >
        <div
          style={{
            width: 16,
            height: 16,
            borderRadius: "50%",
            background: BRAND,
            opacity: pulse,
          }}
        />
        <div style={{ color: "white", fontFamily: "sans-serif", fontWeight: 700, fontSize: 28 }}>
          CLAUDE EDIT
        </div>
      </div>

      <Chip from={35} duration={70} y={1550}>
        🎮 modo gamer activado
      </Chip>
      <Chip from={260} duration={70} y={1550}>
        👍 aprobado
      </Chip>

      {/* bottom progress bar */}
      <div
        style={{
          position: "absolute",
          bottom: 46,
          left: 40,
          right: 40,
          height: 6,
          borderRadius: 4,
          background: "rgba(255,255,255,0.25)",
          opacity: introOutro,
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${progress * 100}%`,
            background: BRAND,
            borderRadius: 4,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

const Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const bgOpacity = interpolate(frame, [0, 20], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  const titleSpring = spring({ frame: frame - 10, fps, config: { damping: 13, mass: 0.7 } });
  const titleScale = interpolate(titleSpring, [0, 1], [0.7, 1]);
  const titleOpacity = interpolate(frame, [10, 26], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  const subOpacity = interpolate(frame, [30, 45], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill
      style={{
        background: BG,
        opacity: bgOpacity,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div
        style={{
          fontFamily: "sans-serif",
          fontSize: 90,
          fontWeight: 900,
          color: "white",
          opacity: titleOpacity,
          transform: `scale(${titleScale})`,
          textAlign: "center",
          padding: "0 60px",
        }}
      >
        Hecho con <span style={{ color: BRAND }}>Claude</span>
      </div>
      <div
        style={{
          fontFamily: "sans-serif",
          fontSize: 30,
          color: "#bbbbbb",
          opacity: subOpacity,
          marginTop: 20,
          textAlign: "center",
        }}
      >
        Remotion + IA = edicion instantanea
      </div>
    </AbsoluteFill>
  );
};

export const Edit: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Sequence from={VIDEO_START} durationInFrames={VIDEO_FRAMES} name="video">
        <EditedVideo />
      </Sequence>
      <Sequence from={0} durationInFrames={INTRO_FRAMES} name="intro">
        <Intro />
      </Sequence>
      <Sequence from={OUTRO_START} durationInFrames={OUTRO_FRAMES} name="outro">
        <Outro />
      </Sequence>
    </AbsoluteFill>
  );
};
