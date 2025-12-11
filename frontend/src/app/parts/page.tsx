"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import {
  Tabs,
  TabsList,
  TabsTrigger,
} from "@/components/ui/tabs";

import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
} from "@/components/ui/card";

import { formatSpecLabel, formatSpecValue, formatCategoryLabel } from "@/lib/utils";

// ---------------------------------------------
// Data Types
// ---------------------------------------------
interface Part {
  id: number;
  name: string;
  manufacturer: string;
  category: string;
  specs: Record<string, any>;
  pricing?: any[];
}

// ---------------------------------------------
// Key Spec Detection (your logic)
// ---------------------------------------------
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

  const pathname = usePathname();

  // ---------------------------------------------
  // FIXED activeTab logic — no "all", no invalid values
  // ---------------------------------------------
  let activeTab = "";

  if (pathname?.startsWith("/parts/category/")) {
    activeTab = pathname.replace("/parts/category/", "");
  }

  // ---------------------------------------------
  // Fetch All Parts
  // ---------------------------------------------
  useEffect(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_URL}/parts/`)
      .then((res) => res.json())
      .then((data) => {
        setParts(data);
        setLoading(false);
      });
  }, []);

  if (loading) return <div className="p-6">Loading parts...</div>;

  // ---------------------------------------------
  // Categories + Labels
  // ---------------------------------------------
  const categories = [
    "cpu",
    "gpu",
    "motherboard",
    "ram",
    "storage",
    "psu",
    "case",
  ];

  const categoryLabels: Record<string, string> = {
    cpu: "CPU",
    gpu: "GPU",
    motherboard: "Motherboard",
    ram: "RAM",
    storage: "Storage",
    psu: "PSU",
    case: "Case",
  };

  // ---------------------------------------------
  // PAGE OUTPUT
  // ---------------------------------------------
  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold mb-4">Parts</h1>

      {/* ---------- CATEGORY TABS ---------- */}
      <Tabs value={activeTab || undefined} className="mb-6">
        <div className="md:hidden overflow-x-auto -mx-6 px-6">
          <TabsList className="inline-flex w-max min-w-full">
            {categories.map((cat) => (
              <TabsTrigger key={cat} value={cat} asChild className="whitespace-nowrap">
                <Link href={`/parts/category/${cat}`}>
                  {categoryLabels[cat]}
                </Link>
              </TabsTrigger>
            ))}
          </TabsList>
        </div>

        <div className="hidden md:block">
          <TabsList className="grid grid-cols-4 lg:grid-cols-7 gap-2 h-auto">
            {categories.map((cat) => (
              <TabsTrigger key={cat} value={cat} asChild className="hover:bg-accent hover:text-black">
                <Link href={`/parts/category/${cat}`}>
                  {categoryLabels[cat]}
                </Link>
              </TabsTrigger>
            ))}
          </TabsList>
        </div>
      </Tabs>

      {/* ---------- PART CARDS GRID ---------- */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {parts.map((part) => {
          const [specKey, specValue] = getPrimarySpec(part);

          return (
            <Link
              key={part.id}
              href={`/parts/${part.id}`}
              className="transition-transform hover:scale-[1.02]"
            >
              <Card className="hover:shadow-lg transition-shadow">
                <CardHeader>
                  <CardTitle className="text-xl">{part.name}</CardTitle>
                  <CardDescription className="capitalize">
                    {formatCategoryLabel(part.category)} • {part.manufacturer}
                  </CardDescription>
                </CardHeader>

                <CardContent className="text-sm">
                  {/* KEY SPEC */}
                  {specKey && (
                    <p>
                      <span className="font-medium">
                        {formatSpecLabel(specKey)}:
                      </span>{" "}
                      {String(specValue)}
                    </p>
                  )}
                </CardContent>
              </Card>
            </Link>
          );
        })}
      </div>
    </div>
  );
}