"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Loader2, PackagePlus, Trash2 } from "lucide-react";

interface Build {
  id: number;
  name: string;
  description: string;
  created_at: string;
  updated_at: string;
  total_price?: number;
}

export default function BuildsList() {
  const router = useRouter();
  const [builds, setBuilds] = useState<Build[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchBuilds();
  }, []);

  const fetchBuilds = async () => {
    try {
      const token = localStorage.getItem("token");

      if (!token) {
        setError("You must be logged in to view builds");
        setLoading(false);
        return;
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/builds/me`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (!response.ok) {
        throw new Error("Failed to fetch builds");
      }

      const data = await response.json();
      
      // Fetch total price for each build
      const buildsWithTotals = await Promise.all(
        data.map(async (build: Build) => {
          try {
            const totalResponse = await fetch(
              `${process.env.NEXT_PUBLIC_API_URL}/builds/${build.id}/total`,
              {
                headers: {
                  Authorization: `Bearer ${token}`,
                },
              }
            );
            
            if (totalResponse.ok) {
              const totalData = await totalResponse.json();
              return { ...build, total_price: totalData.total_price };
            }
          } catch (err) {
            console.error(`Failed to fetch total for build ${build.id}:`, err);
          }
          return build;
        })
      );
      
      setBuilds(buildsWithTotals);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load builds");
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      year: "numeric",
      month: "long",
      day: "numeric",
    });
  };

  const handleDeleteBuild = async (buildId: number, buildName: string, e: React.MouseEvent) => {
    // Stop the click from propagating to the card
    e.stopPropagation();

    if (!confirm(`Are you sure you want to delete "${buildName}"? This action cannot be undone.`)) {
      return;
    }

    try {
      const token = localStorage.getItem("token");

      if (!token) {
        alert("You must be logged in to delete builds");
        return;
      }

      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}`,
        {
          method: "DELETE",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to delete build");
      }

      // Refresh the builds list
      await fetchBuilds();
    } catch (err) {
      console.error("Error deleting build:", err);
      alert(err instanceof Error ? err.message : "Failed to delete build");
    }
  };

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-center min-h-[400px]">
          <Loader2 className="h-8 w-8 animate-spin text-primary" />
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-2xl mx-auto text-center">
          <p className="text-red-500 mb-4">{error}</p>
          <Button onClick={() => router.push("/builds")}>Go Back</Button>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-4xl font-bold mb-2">My Builds</h1>
            <p className="text-muted-foreground">
              {builds.length} {builds.length === 1 ? "build" : "builds"} total
            </p>
          </div>
          <Button onClick={() => router.push("/builds")} className="cursor-pointer">
            <PackagePlus className="h-4 w-4 mr-2" />
            New Build
          </Button>
        </div>

        {builds.length === 0 ? (
          <Card className="text-center py-12">
            <CardContent>
              <p className="text-muted-foreground mb-4">
                You haven't created any builds yet.
              </p>
              <Button onClick={() => router.push("/builds")}>
                Create Your First Build
              </Button>
            </CardContent>
          </Card>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {builds.map((build) => (
              <Card
                key={build.id}
                className="hover:shadow-lg transition-shadow cursor-pointer"
                onClick={() => router.push(`/builds/${build.id}`)}
              >
                <CardHeader>
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <CardTitle className="line-clamp-1">{build.name}</CardTitle>
                      <CardDescription className="line-clamp-2">
                        {build.description}
                      </CardDescription>
                    </div>
                    <Button
                      variant="destructive"
                      size="icon"
                      onClick={(e) => handleDeleteBuild(build.id, build.name, e)}
                      className="cursor-pointer shrink-0 h-8 w-8"
                    >
                      <Trash2 className="h-4 w-4" />
                    </Button>
                  </div>
                </CardHeader>
                <CardContent>
                  {build.total_price !== undefined && (
                    <div className="text-lg font-semibold">
                      Total: ${build.total_price.toFixed(2)}
                    </div>
                  )}
                </CardContent>
                <CardFooter className="flex items-center justify-between">
                  <p className="text-xs text-muted-foreground">
                    {formatDate(build.created_at)}
                  </p>
                  <Button variant="outline" className="cursor-pointer">
                    View Build
                  </Button>
                </CardFooter>
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}