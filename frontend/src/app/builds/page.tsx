"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { PlusCircle, Search } from "lucide-react";

interface CreateBuildRequest {
  name: string;
  description: string;
}

interface CreateBuildResponse {
  id: number;
  name: string;
  description: string;
  created_at: string;
  updated_at: string;
}

export default function Builds() {
  const router = useRouter();
  
  // Create Build Modal State
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false);
  const [buildName, setBuildName] = useState("");
  const [buildDescription, setBuildDescription] = useState("");
  const [isCreating, setIsCreating] = useState(false);
  const [createError, setCreateError] = useState<string | null>(null);

  const handleCreateBuild = async () => {
    if (!buildName.trim() || !buildDescription.trim()) {
      setCreateError("Please fill in all fields");
      return;
    }

    setIsCreating(true);
    setCreateError(null);

    try {
      const token = localStorage.getItem("token");
      
      if (!token) {
        setCreateError("You must be logged in to create a build");
        setIsCreating(false);
        return;
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/builds`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Bearer ${token}`,
        },
        body: JSON.stringify({
          name: buildName,
          description: buildDescription,
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to create build");
      }

      const newBuild = await response.json();

      // Navigate to the newly created build
      router.push(`/builds/${newBuild.id}`);
    } catch (error) {
      setCreateError(error instanceof Error ? error.message : "Failed to create build");
    } finally {
      setIsCreating(false);
    }
  };

  const resetCreateModal = () => {
    setBuildName("");
    setBuildDescription("");
    setCreateError(null);
    setIsCreateModalOpen(false);
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-4xl font-bold mb-2">My Builds</h1>
        <p className="text-muted-foreground mb-8">
          Create and manage your custom PC builds
        </p>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Create New Build Card */}
          <Card className="hover:shadow-lg transition-shadow cursor-pointer flex flex-col" onClick={() => setIsCreateModalOpen(true)}>
            <CardHeader>
              <div className="flex items-center gap-2">
                <PlusCircle className="h-6 w-6 text-primary" />
                <CardTitle>Create New Build</CardTitle>
              </div>
              <CardDescription>
                Start building your dream PC from scratch
              </CardDescription>
            </CardHeader>
            <CardContent className="flex-grow">
              <p className="text-sm text-muted-foreground">
                Choose components, compare prices, and create the perfect gaming or workstation PC build.
              </p>
            </CardContent>
            <CardFooter>
              <Button className="w-full cursor-pointer">
                Get Started
              </Button>
            </CardFooter>
          </Card>

          {/* View All Builds Card */}
          <Card className="hover:shadow-lg transition-shadow cursor-pointer flex flex-col" onClick={() => router.push('/builds/list')}>
            <CardHeader>
              <div className="flex items-center gap-2">
                <Search className="h-6 w-6 text-primary" />
                <CardTitle>View All Builds</CardTitle>
              </div>
              <CardDescription>
                Browse and manage your saved builds
              </CardDescription>
            </CardHeader>
            <CardContent className="flex-grow">
              <p className="text-sm text-muted-foreground">
                View all your PC builds, edit existing configurations, or continue building where you left off.
              </p>
            </CardContent>
            <CardFooter>
              <Button className="w-full cursor-pointer">
                Browse Builds
              </Button>
            </CardFooter>
          </Card>
        </div>
      </div>

      {/* Create Build Modal */}
      <Dialog open={isCreateModalOpen} onOpenChange={setIsCreateModalOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Create New Build</DialogTitle>
            <DialogDescription>
              Enter a name and description for your new PC build.
            </DialogDescription>
          </DialogHeader>

          <div className="space-y-4 py-4">
            <div className="space-y-2">
              <Label htmlFor="build-name">Build Name</Label>
              <Input
                id="build-name"
                placeholder="e.g., Gaming Beast 2024"
                value={buildName}
                onChange={(e) => setBuildName(e.target.value)}
                disabled={isCreating}
                maxLength={100}
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="build-description">Description</Label>
              <Textarea
                id="build-description"
                placeholder="e.g., High-end gaming PC for 4K gaming"
                value={buildDescription}
                onChange={(e) => setBuildDescription(e.target.value)}
                disabled={isCreating}
                rows={4}
                maxLength={500}
                className="resize-none"
              />
            </div>

            {createError && (
              <p className="text-sm text-red-500">{createError}</p>
            )}
          </div>

          <DialogFooter>
            <Button
              variant="outline"
              onClick={resetCreateModal}
              disabled={isCreating}
            >
              Cancel
            </Button>
            <Button onClick={handleCreateBuild} disabled={isCreating}>
              {isCreating ? "Creating..." : "Create Build"}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
}