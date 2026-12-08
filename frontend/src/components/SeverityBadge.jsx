import { OctagonAlert, TriangleAlert, Info } from "lucide-react";

const STYLES = {
  Critical: { icon: OctagonAlert, cls: "bg-red-950 text-red-300 border-red-700" },
  Severe: { icon: TriangleAlert, cls: "bg-orange-950 text-orange-300 border-orange-700" },
  Moderate: { icon: Info, cls: "bg-yellow-950 text-yellow-300 border-yellow-700" },
};

export default function SeverityBadge({ level }) {
  const { icon: Icon, cls } = STYLES[level] ?? STYLES.Moderate;
  return (
    <span className={`inline-flex items-center gap-1 rounded border px-2 py-0.5 text-xs font-semibold ${cls}`}>
      <Icon className="h-3.5 w-3.5" aria-hidden="true" />
      {level}
    </span>
  );
}