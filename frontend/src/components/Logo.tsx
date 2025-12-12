import { ComputerIcon } from "lucide-react";
import Link from "next/link";

export default function Logo() {
	return (
		<Link
			href="/"
			className="flex items-center gap-2"
		>
			<ComputerIcon className="h-11 w-11 stroke-primary stroke-[1.5]" />
			<p className="bg-gradient-to-r from-primary to-primary/80 bg-clip-text text-3xl font-bold leading-tight tracking-tighter text-transparent">
				UsedPCBuilder
			</p>
		</Link>
	);
}