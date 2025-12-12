"use client";

import { useEffect, useState } from "react";
import { useParams, useSearchParams, useRouter } from "next/navigation";
import Link from "next/link";
import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
  CardFooter,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { formatSpecLabel, formatSpecValue, formatCategoryLabel } from "@/lib/utils";

interface Pricing {
  id: number;
  source: string;
  condition: string;
  price: number;
  url?: string | null;
}

interface Part {
  id: number;
  name: string;
  manufacturer: string;
  category: string;
  specs: Record<string, any>;
  pricing?: Pricing[];
}

export default function PartDetailPage() {
  const { id } = useParams();
  const [part, setPart] = useState<Part | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_URL}/parts/${id}`)
      .then((res) => res.json())
      .then((data) => {
        setPart(data);
        setLoading(false);
      });
  }, [id]);

  if (loading || !part) {
    return <div className="p-6 text-xl">Loading part...</div>;
  }

  return (
    <div className="p-6 flex justify-center">
      <div className="w-full max-w-3xl">
        <Button variant="outline" asChild className="mb-4">
          <Link href="/parts">← Back to Parts</Link>
        </Button>
      <Card className="w-full max-w-3xl shadow-lg">
        
        {/* ---------- HEADER ---------- */}
        <CardHeader>
          <CardTitle className="text-3xl">{part.name}</CardTitle>
          <CardDescription className="capitalize">
            {formatCategoryLabel(part.category)}
          </CardDescription>
        </CardHeader>

        {/* ---------- CONTENT ---------- */}
        <CardContent className="space-y-8">

          {/* SPECS */}
            <div>
                <h2 className="text-xl font-semibold mb-3">Specifications</h2>

                <dl className="grid grid-cols-2 gap-x-4 gap-y-2 text-sm">
                    <div className="contents">
                        <dt className="font-medium">
                          Manufacturer
                        </dt>
                      <dd>{part.manufacturer}</dd>
                    </div>
                    {Object.entries(part.specs).map(([key, value]) => (
                        <div key={key} className="contents">
                            <dt className="font-medium">
                                {formatSpecLabel(key)}
                            </dt>
                        <dd>{formatSpecValue(value)}</dd>
                    </div>
                 ))}
            </dl>
        </div>


          {/* PRICING */}
          <div>
            <h2 className="text-xl font-semibold mb-3">Pricing</h2>

            {!part.pricing || part.pricing.length === 0 ? (
              <p className="text-muted-foreground">
                No pricing available for this part.
              </p>
            ) : (
              <div className="space-y-3">
                {part.pricing.map((p) => (
                  <Card key={p.id} className="p-4 bg-secondary hover:bg-muted transition">
                    <div className="flex justify-between items-center">
                      <div>
                        <p className="font-semibold">
                          {p.source}
                          <span className="text-xs text-muted-foreground">
                            {" "}
                            ({p.condition})
                          </span>
                        </p>

                        <p className="text-lg font-bold">
                          ${p.price.toFixed(2)}
                        </p>
                      </div>

                      {p.url && (
                        <a
                          href={p.url}
                          target="_blank"
                          className="text-blue-400 underline text-sm"
                        >
                          View Listing
                        </a>
                      )}
                    </div>
                  </Card>
                ))}
              </div>
            )}
          </div>
        </CardContent>
        <CardFooter className="text-sm text-muted-foreground">
        </CardFooter>
      </Card>
    </div>
    </div>
  );
}
