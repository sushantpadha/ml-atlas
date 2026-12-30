import type { SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement>;

function Svg({ className = "", children, ...props }: IconProps) {
  return (
    <svg
      viewBox="0 0 16 16"
      width="15"
      height="15"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.3"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      className={className ? "ico " + className : "ico"}
      {...props}
    >
      {children}
    </svg>
  );
}

export function IconUnread(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="8" cy="8" r="4.75" />
    </Svg>
  );
}

export function IconReading(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="8" cy="8" r="4.75" />
      <path d="M8 3.25a4.75 4.75 0 0 0 0 9.5Z" fill="currentColor" stroke="none" />
    </Svg>
  );
}

export function IconDone(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="8" cy="8" r="4.75" fill="currentColor" stroke="currentColor" />
      <path d="M5.75 8.15 7.25 9.7 10.4 6.45" stroke="var(--paper)" strokeWidth="1.45" />
    </Svg>
  );
}

export function IconTick({ done, ...props }: IconProps & { done: boolean }) {
  return done ? <IconDone {...props} /> : <IconUnread {...props} />;
}

export function IconNote(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M4.25 2.75h5.5l2 2v8.5h-7.5Z" />
      <path d="M9.75 2.75v2h2" />
      <path d="M6.25 8h3.5M6.25 10.5h2.25" />
    </Svg>
  );
}

export function IconPlus(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M8 3.75v8.5M3.75 8h8.5" />
    </Svg>
  );
}

export function IconMinus(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M3.75 8h8.5" />
    </Svg>
  );
}

export function IconArrowLeft(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M12.75 8H3.25M6.75 4.5 3.25 8l3.5 3.5" />
    </Svg>
  );
}

export function IconArrowRight(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M3.25 8h9.5M9.25 4.5 12.75 8l-3.5 3.5" />
    </Svg>
  );
}

export function IconHash(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M3.25 6h9.5M2.75 10h9.5M6.75 2.75l-1.5 10.5M10.75 2.75l-1.5 10.5" />
    </Svg>
  );
}

export function IconSearch(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="7.25" cy="7.25" r="4.25" />
      <path d="M10.4 10.4 13.25 13.25" />
    </Svg>
  );
}

export function IconSun(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="8" cy="8" r="2.9" />
      <path d="M8 2.2v1.3M8 12.5v1.3M2.2 8h1.3M12.5 8h1.3M3.9 3.9l.95.95M11.15 11.15l.95.95M12.1 3.9l-.95.95M4.85 11.15l-.95.95" />
    </Svg>
  );
}

export function IconMoon(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M12.6 9.8A4.9 4.9 0 0 1 6.2 3.4a5.1 5.1 0 1 0 6.4 6.4Z" />
    </Svg>
  );
}

export function IconInfo(props: IconProps) {
  return (
    <Svg {...props}>
      <circle cx="8" cy="8" r="5" />
      <path d="M8 7.5v3.25M8 5.25h.01" />
    </Svg>
  );
}

export function IconExternal(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M6.5 3.5H3.75a1 1 0 0 0-1 1v7.75a1 1 0 0 0 1 1h7.75a1 1 0 0 0 1-1V9.5" />
      <path d="M9.5 2.75h3.75V6.5M13.25 2.75 7.5 8.5" />
    </Svg>
  );
}

export function IconChevronDown(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M4.25 6.25 8 10l3.75-3.75" />
    </Svg>
  );
}

export function IconKeyboard(props: IconProps) {
  return (
    <Svg {...props}>
      <rect x="1.75" y="4" width="12.5" height="8" rx="1.25" />
      <path d="M4.25 6.5h.01M6.75 6.5h.01M9.25 6.5h.01M11.75 6.5h.01M5 9.5h6" />
    </Svg>
  );
}

export function IconBook(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M2.75 3.5h4a1.5 1.5 0 0 1 1.5 1.5v7.75a1.25 1.25 0 0 0-1.25-1.25h-4.25Z" />
      <path d="M13.25 3.5h-4a1.5 1.5 0 0 0-1.5 1.5v7.75a1.25 1.25 0 0 1 1.25-1.25h4.25Z" />
    </Svg>
  );
}

export function IconCopy(props: IconProps) {
  return (
    <Svg {...props}>
      <rect x="5.25" y="5.25" width="7.5" height="8" rx="1.25" />
      <path d="M3.25 10.75V4a1.25 1.25 0 0 1 1.25-1.25h5.75" />
    </Svg>
  );
}

export function IconCheck(props: IconProps) {
  return (
    <Svg {...props}>
      <path d="M3.25 8.5 6.5 11.75 12.75 4.75" />
    </Svg>
  );
}
