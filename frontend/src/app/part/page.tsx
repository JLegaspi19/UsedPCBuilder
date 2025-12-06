"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { formatSpecLabel } from "@/lib/utils";

interface Part {
  id: number;
  name: string;
  category: string;
  manufacturer: string;
  specs: Record<string, any>;
}

function getPrimarySpec(part: any): [string, any] {
  const specs = part.specs ?? {};

  switch (part.category.toLowerCase()) {
    case "cpu":
      return ["socket", specs.socket];

    case "gpu":
      return ["tdp_watts", specs.tdp_watts];

    case "ram":
      return ["capacity_gb", specs.capacity_gb];

    case "storage":
      return ["capacity_gb", specs.capacity_gb];

    case "psu":
      return ["wattage", specs.wattage];

    case "motherboard":
      return ["socket", specs.socket];

    case "case":
      return ["form_factor", specs.form_factor];

    default: {
      const first = Object.entries(specs)[0];
      return first ? [first[0], first[1]] : ["", ""];
    }
  }
}

export default function PartsPage() {
  const [parts, setParts] = useState<Part[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("http://localhost:8000/parts")
      .then((res) => res.json())
      .then((data) => {
        setParts(data);
        setLoading(false);
      });
  }, []);

  if (loading) return <div className="p-6">Loading parts...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold mb-6">All Parts</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {parts.map((part) => {
          const [specKey, specValue] = getPrimarySpec(part);

          return (
            <Link
              key={part.id}
              href={`/parts/${part.id}`}
              className="block border rounded-xl p-4 bg-secondary hover:bg-muted transition shadow"
            >
              <h2 className="text-xl font-bold">{part.name}</h2>

              <p className="capitalize text-muted-foreground">
                {part.category}
              </p>

              <p className="text-muted-foreground">{part.manufacturer}</p>

              {specKey && (
                <p className="text-sm mt-2">
                  <span className="font-medium">
                    {formatSpecLabel(specKey)}:
                  </span>{" "}
                  {String(specValue)}
                </p>
              )}
            </Link>
          );
        })}
      </div>
    </div>
  );
}
