import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}


export function formatSpecLabel(key: string) {
  let label = key.replace(/_/g, " ");
  label = label.replace(/\b\w/g, (char) => char.toUpperCase());
  label = label
    .replace("Gb", "GB")
    .replace("Mhz", "MHz")
    .replace("Watts", "(W)")
    .replace("Wattage", "Wattage (W)")
    .replace("Length Mm", "Length (mm)")
    .replace("Max Gpu Length Mm", "Max GPU Length (mm)")
    .replace("Max Gpu Length (mm)", "Max GPU Length (mm)")
    .replace("Pcie Slots", "PCIe Slots")
    .replace("Tdp", "Thermal Design Power")
    .replace("Type", "Platform Type")
    .replace("true", "Yes");
  return label;
}

export function formatSpecValue(value: any): string {
  if (typeof value === 'boolean') {
    return value ? 'Yes' : 'No';
  }
  return String(value);
}

export function formatCategoryLabel(category: string): string {
  const categoryLabels: Record<string, string> = {
    cpu: "CPU",
    gpu: "GPU",
    motherboard: "Motherboard",
    ram: "RAM",
    storage: "Storage",
    psu: "Power Supply",
    case: "Case",
  };
  
  return categoryLabels[category.toLowerCase()] || category;
}


export function formatCondition(condition: string): string {
  return condition.charAt(0).toUpperCase() + condition.slice(1).toLowerCase();
}
