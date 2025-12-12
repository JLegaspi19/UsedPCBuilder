"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { Card, CardHeader, CardTitle, CardDescription, CardContent } from "@/components/ui/card";
import { formatSpecLabel, formatSpecValue, formatCategoryLabel } from "@/lib/utils";
import { Button } from "@/components/ui/button";


interface Part {
  id: number;
  name: string;
  manufacturer: string;
  category: string;
  specs: Record<string, any>;
}

function getPrimarySpec(part: any): [string, any] {
  const specs = part.specs ?? {};

  switch (part.category.toLowerCase()) {
    case "cpu": return ["socket", specs.socket];
    case "gpu": return ["tdp_watts", specs.tdp_watts];
    case "ram": return ["capacity_gb", specs.capacity_gb];
    case "storage": return ["capacity_gb", specs.capacity_gb];
    case "psu": return ["wattage", specs.wattage];
    case "motherboard": return ["socket", specs.socket];
    case "case": return ["form_factor", specs.form_factor];
    default: {
      const first = Object.entries(specs)[0];
      return first ? [first[0], first[1]] : ["", ""];
    }
  }
}

export default function CategoryPage() {
  const { category } = useParams();
  const [parts, setParts] = useState<Part[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_URL}/parts/category/${category}`)
      .then((res) => res.json())
      .then((data) => {
        setParts(data);
        setLoading(false);
      });
  }, [category]);

  if (loading) return <div className="p-6 text-xl">Loading...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold mb-6 capitalize">
        {category} 
      </h1>

        <Button variant="outline" asChild className="mb-4">
        <Link href="/parts">← Back to All Parts</Link>
        </Button>

      {/* GRID */}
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
                  {specKey && (
                    <p>
                      <span className="font-medium">{formatSpecLabel(specKey)}:</span>{" "}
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
