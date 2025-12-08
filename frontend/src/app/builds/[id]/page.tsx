"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { Loader2, Plus, Trash2, Pencil } from "lucide-react";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { formatSpecLabel, formatSpecValue, formatCategoryLabel, formatCondition } from "@/lib/utils";

import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

interface Pricing {
  id: number;
  source: string;
  condition: string;
  price: number;
  url: string | null;
}

interface Part {
  id: number;
  name: string;
  manufacturer: string;
  category: string;
  specs: Record<string, any>;
  pricing: Pricing[];
}

interface BuildPart {
  id: number;
  part_id: number;
  selected_pricing_id: number;
  quantity: number;
  part: Part;
  selected_pricing: Pricing;
}

interface Build {
  id: number;
  name: string;
  description: string;
  created_at: string;
  updated_at: string;
  build_parts: BuildPart[];
}

const CATEGORIES = ["cpu", "gpu", "motherboard", "ram", "storage", "psu", "case"];

const CATEGORY_LABELS: Record<string, string> = {
  cpu: "CPU",
  gpu: "GPU",
  motherboard: "Motherboard",
  ram: "RAM",
  storage: "Storage",
  psu: "PSU",
  case: "Case",
};

export default function BuildDetail() {
  const params = useParams();
  const router = useRouter();
  const buildId = params.id as string;

  const [build, setBuild] = useState<Build | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [buildTotal, setBuildTotal] = useState<number | null>(null);

  // Add Part Modal State
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState<string>("");
  const [availableParts, setAvailableParts] = useState<Part[]>([]);
  const [loadingParts, setLoadingParts] = useState(false);
  const [selectedPartId, setSelectedPartId] = useState<string>("");
  const [selectedPricingId, setSelectedPricingId] = useState<string>("");
  const [addingPart, setAddingPart] = useState(false);

  // Edit Build Modal State
  const [isEditModalOpen, setIsEditModalOpen] = useState(false);
  const [editBuildName, setEditBuildName] = useState("");
  const [editBuildDescription, setEditBuildDescription] = useState("");
  const [editingBuild, setEditingBuild] = useState(false);
  const [editError, setEditError] = useState<string | null>(null);

  useEffect(() => {
    fetchBuild();
  }, [buildId]);

  const fetchBuild = async () => {
    try {
      const token = localStorage.getItem("token");

      if (!token) {
        setError("You must be logged in to view this build");
        setLoading(false);
        return;
      }

      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to fetch build");
      }

      const data = await response.json();
      setBuild(data);
      
      // Fetch the total price
      await fetchBuildTotal(token);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load build");
    } finally {
      setLoading(false);
    }
  };

  const fetchBuildTotal = async (token: string) => {
    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}/total`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      if (response.ok) {
        const data = await response.json();
        setBuildTotal(data.total_price);
      }
    } catch (err) {
      console.error("Failed to fetch build total:", err);
      setBuildTotal(null);
    }
  };

  const openAddModal = async (category: string) => {
    setSelectedCategory(category);
    setIsAddModalOpen(true);
    setSelectedPartId("");
    setSelectedPricingId("");
    setLoadingParts(true);

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/parts/category/${category}`
      );

      if (!response.ok) {
        throw new Error("Failed to fetch parts");
      }

      const data = await response.json();
      setAvailableParts(data);
    } catch (err) {
      console.error("Error fetching parts:", err);
      setAvailableParts([]);
    } finally {
      setLoadingParts(false);
    }
  };

  const handleAddPart = async () => {
    if (!selectedPartId || !selectedPricingId) {
      return;
    }

    setAddingPart(true);

    try {
      const token = localStorage.getItem("token");

      if (!token) {
        throw new Error("You must be logged in");
      }

      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}/${selectedCategory}`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            part_id: parseInt(selectedPartId),
            selected_pricing_id: parseInt(selectedPricingId),
          }),
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to add part");
      }

      // Refresh the build
      await fetchBuild();
      setIsAddModalOpen(false);
    } catch (err) {
      console.error("Error adding part:", err);
      alert(err instanceof Error ? err.message : "Failed to add part");
    } finally {
      setAddingPart(false);
    }
  };

  const handleRemovePart = async (buildPartId: number) => {
    if (!confirm("Are you sure you want to remove this part?")) {
      return;
    }

    try {
      const token = localStorage.getItem("token");

      if (!token) {
        throw new Error("You must be logged in");
      }

      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}/parts/${buildPartId}`,
        {
          method: "DELETE",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to remove part");
      }

      // Refresh the build
      await fetchBuild();
    } catch (err) {
      console.error("Error removing part:", err);
      alert(err instanceof Error ? err.message : "Failed to remove part");
    }
  };

  const openEditModal = () => {
    if (build) {
      setEditBuildName(build.name);
      setEditBuildDescription(build.description);
      setEditError(null);
      setIsEditModalOpen(true);
    }
  };

  const handleEditBuild = async () => {
    if (!editBuildName.trim() || !editBuildDescription.trim()) {
      setEditError("Please fill in all fields");
      return;
    }

    setEditingBuild(true);
    setEditError(null);

    try {
      const token = localStorage.getItem("token");

      if (!token) {
        throw new Error("You must be logged in");
      }

      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/builds/${buildId}`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            name: editBuildName,
            description: editBuildDescription,
          }),
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to update build");
      }

      // Refresh the build
      await fetchBuild();
      setIsEditModalOpen(false);
    } catch (err) {
      setEditError(err instanceof Error ? err.message : "Failed to update build");
    } finally {
      setEditingBuild(false);
    }
  };

  const getPartForCategory = (category: string): BuildPart | undefined => {
    return build?.build_parts.find((bp) => bp.part.category === category);
  };

  const selectedPart = availableParts.find(
    (p) => p.id === parseInt(selectedPartId)
  );

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-center min-h-[400px]">
          <Loader2 className="h-8 w-8 animate-spin text-primary" />
        </div>
      </div>
    );
  }

  if (error || !build) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-2xl mx-auto text-center">
          <p className="text-red-500 mb-4">{error || "Build not found"}</p>
          <Button onClick={() => router.push("/builds/list")} className="cursor-pointer">
            Back to Builds
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <Button
            variant="outline"
            onClick={() => router.push("/builds/list")}
            className="mb-4 cursor-pointer"
          >
            ← Back to Builds
          </Button>
          <div className="flex items-start justify-between">
            <div>
              <h1 className="text-4xl font-bold mb-2">{build.name}</h1>
              <p className="text-muted-foreground">{build.description}</p>
              {buildTotal !== null && (
                <p className="text-2xl font-semibold mt-4">
                  Total: ${buildTotal.toFixed(2)}
                </p>
              )}
            </div>
            <Button
              variant="outline"
              size="sm"
              onClick={openEditModal}
              className="cursor-pointer"
            >
              <Pencil className="h-4 w-4 mr-2" />
              Edit
            </Button>
          </div>
        </div>

        {/* Components Grid */}
        <div className="space-y-4">
          {CATEGORIES.map((category) => {
            const buildPart = getPartForCategory(category);

            return (
              <Card key={category}>
                <CardHeader>
                  <div className="flex items-center justify-between">
                    <div>
                      <CardTitle>{CATEGORY_LABELS[category]}</CardTitle>
                      {buildPart && (
                        <CardDescription className="mt-2">
                          {buildPart.part.name} - {buildPart.part.manufacturer}
                        </CardDescription>
                      )}
                    </div>
                    <div className="flex gap-2">
                      {buildPart ? (
                        <Button
                          variant="destructive"
                          size="sm"
                          onClick={() => handleRemovePart(buildPart.id)}
                          className="cursor-pointer"
                        >
                          <Trash2 className="h-4 w-4" />
                        </Button>
                      ) : (
                        <Button
                          variant="outline"
                          size="sm"
                          onClick={() => openAddModal(category)}
                          className="cursor-pointer"
                        >
                          <Plus className="h-4 w-4 mr-2" />
                          Add {CATEGORY_LABELS[category]}
                        </Button>
                      )}
                    </div>
                  </div>
                </CardHeader>
                {buildPart && (
                  <CardContent>
                    <div className="space-y-4">
                      {/* Specs Section */}
                      <div>
                        <h3 className="text-sm font-semibold mb-2">Specifications</h3>
                        <dl className="grid grid-cols-[auto_1fr] gap-x-8 gap-y-2 text-sm max-w-md">
                          {/* Manufacturer */}
                          <div className="contents">
                            <dt className="font-medium capitalize text-muted-foreground">
                              Manufacturer
                            </dt>
                            <dd>{buildPart.part.manufacturer}</dd>
                          </div>
                          
                          {/* Other specs */}
                          {Object.entries(buildPart.part.specs).map(([key, value]) => (
                            <div key={key} className="contents">
                              <dt className="font-medium text-muted-foreground">
                                {formatSpecLabel(key)}
                              </dt>
                              <dd>{String(value)}</dd>
                            </div>
                          ))}
                        </dl>
                      </div>

                      {/* Pricing and Actions Section */}
                      <div className="pt-2 border-t space-y-2">
                        <div>
                          <div className="space-y-1">
                            <p className="text-sm">
                              <span className="font-medium">Price:</span> $
                              {buildPart.selected_pricing.price}
                            </p>
                            <p className="text-sm">
                              <span className="font-medium">Retailer:</span>{" "}
                              {buildPart.selected_pricing.source}
                            </p>
                            <p className="text-sm">
                              <span className="font-medium">Condition:</span>{" "}
                              {formatCondition(buildPart.selected_pricing.condition)}
                            </p>
                          </div>
                        </div>
                      </div>
                    </div>
                  </CardContent>
                )}
              </Card>
            );
          })}
        </div>
      </div>

      {/* Add Part Modal */}
      <Dialog open={isAddModalOpen} onOpenChange={setIsAddModalOpen}>
        <DialogContent className="max-w-2xl">
          <DialogHeader>
            <DialogTitle>Add {CATEGORY_LABELS[selectedCategory]}</DialogTitle>
            <DialogDescription>
              Select a part and pricing option to add to your build
            </DialogDescription>
          </DialogHeader>

          <div className="space-y-4 py-4">
            {loadingParts ? (
              <div className="flex items-center justify-center py-8">
                <Loader2 className="h-6 w-6 animate-spin" />
              </div>
            ) : (
              <>
                {/* Part Selection */}
                <div className="space-y-2">
                  <Label>Select Part</Label>
                  <Select value={selectedPartId} onValueChange={setSelectedPartId}>
                    <SelectTrigger>
                      <SelectValue placeholder="Choose a part..." />
                    </SelectTrigger>
                    <SelectContent>
                      {availableParts.map((part) => (
                        <SelectItem key={part.id} value={part.id.toString()}>
                          {part.name} - {part.manufacturer}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                {/* Pricing Selection */}
                {selectedPart && selectedPart.pricing.length > 0 && (
                  <div className="space-y-2">
                    <Label>Select Pricing</Label>
                    <Select
                      value={selectedPricingId}
                      onValueChange={setSelectedPricingId}
                    >
                      <SelectTrigger>
                        <SelectValue placeholder="Choose pricing..." />
                      </SelectTrigger>
                      <SelectContent>
                        {selectedPart.pricing.map((pricing) => (
                          <SelectItem
                            key={pricing.id}
                            value={pricing.id.toString()}
                          >
                            ${pricing.price} - {pricing.source} (
                            {pricing.condition})
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                )}
              </>
            )}
          </div>

          <div className="flex justify-end gap-2">
            <Button
              variant="outline"
              onClick={() => setIsAddModalOpen(false)}
              disabled={addingPart}
              className="cursor-pointer"
            >
              Cancel
            </Button>
            <Button
              onClick={handleAddPart}
              disabled={!selectedPartId || !selectedPricingId || addingPart}
              className="cursor-pointer"
            >
              {addingPart ? "Adding..." : "Add Part"}
            </Button>
          </div>
        </DialogContent>
      </Dialog>

      {/* Edit Build Modal */}
      <Dialog open={isEditModalOpen} onOpenChange={setIsEditModalOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Edit Build</DialogTitle>
            <DialogDescription>
              Update your build's name and description
            </DialogDescription>
          </DialogHeader>

          <div className="space-y-4 py-4">
            <div className="space-y-2">
              <Label htmlFor="edit-build-name">Build Name</Label>
              <Input
                id="edit-build-name"
                placeholder="e.g., Gaming Beast 2024"
                value={editBuildName}
                onChange={(e) => setEditBuildName(e.target.value)}
                disabled={editingBuild}
                maxLength={100}
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="edit-build-description">Description</Label>
              <Textarea
                id="edit-build-description"
                placeholder="e.g., High-end gaming PC for 4K gaming"
                value={editBuildDescription}
                onChange={(e) => setEditBuildDescription(e.target.value)}
                disabled={editingBuild}
                rows={4}
                maxLength={500}
                className="resize-none"
              />
            </div>

            {editError && (
              <p className="text-sm text-red-500">{editError}</p>
            )}
          </div>

          <div className="flex justify-end gap-2">
            <Button
              variant="outline"
              onClick={() => setIsEditModalOpen(false)}
              disabled={editingBuild}
              className="cursor-pointer"
            >
              Cancel
            </Button>
            <Button
              onClick={handleEditBuild}
              disabled={editingBuild}
              className="cursor-pointer"
            >
              {editingBuild ? "Saving..." : "Save Changes"}
            </Button>
          </div>
        </DialogContent>
      </Dialog>
    </div>
  );
}