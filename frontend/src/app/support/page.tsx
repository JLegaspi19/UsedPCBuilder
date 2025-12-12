import { Mail, Phone, MapPin, Cpu, HardDrive, MonitorSpeaker } from "lucide-react";
import {
	Card,
	CardContent,
	CardDescription,
	CardHeader,
	CardTitle,
} from "@/components/ui/card";

export default function SupportPage() {
	return (
		<div className="container mx-auto px-4 py-12 max-w-7xl">
			{/* Two Column Layout - About and Contact */}
			<div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
				{/* About Card */}
				<Card className="h-full">
					<CardHeader>
						<CardTitle className="text-2xl">About</CardTitle>
						<CardDescription>
							UsedPCBuilder allows you to curate custom parts lists for gaming PCs, utilizting pricing from multiple different websites 
							to allow you to get the best price possible on your dream Gaming PC!
						</CardDescription>
					</CardHeader>
					<CardContent className="space-y-4 text-muted-foreground">
						<p>
							Why UsedPCBuilder?
						</p>
						<ul className="list-disc list-inside space-y-2 ml-2">
							<li>Browse new and used PC parts across various retailers and marketplaces</li>
							<li>Compare prices across marketplaces</li>
							<li>Access detailed specifications of individual parts</li>
							<li>Realtime live tracking of used parts (coming soon)</li>
							<li>Get personalized recommendations  (coming soon)</li>
							<li>Browse verified builds offering the best performance for your budget </li>
						</ul>
						<p>
							Our goal is to make PC building as accessible and affordable for everyone!
						</p>
					</CardContent>
				</Card>

				{/* Contact Card */}
				<Card className="h-full">
					<CardHeader>
						<CardTitle className="text-2xl">Contact</CardTitle>
						<CardDescription>
							Get in touch with us!
						</CardDescription>
					</CardHeader>
					<CardContent className="space-y-6">
						{/* Email */}
						<div className="flex items-start gap-4">
							<div className="p-2 rounded-lg bg-primary/10 flex-shrink-0">
								<Mail className="h-5 w-5 text-primary" />
							</div>
							<div>
								<h3 className="font-semibold mb-1">Email</h3>
								<a 
									className="text-muted-foreground hover:text-primary transition-colors text-sm"
								>
									support@usedpcbuilder.com
								</a>
								<p className="text-xs text-muted-foreground mt-1">
									Response within 24-48 hours
								</p>
							</div>
						</div>

						{/* Phone */}
						<div className="flex items-start gap-4">
							<div className="p-2 rounded-lg bg-primary/10 flex-shrink-0">
								<Phone className="h-5 w-5 text-primary" />
							</div>
							<div>
								<h3 className="font-semibold mb-1">Phone</h3>
								<a 
									className="text-muted-foreground hover:text-primary transition-colors text-sm"
								>
									(123) 456-7890
								</a>
								<p className="text-xs text-muted-foreground mt-1">
									Mon-Fri, 9am-5pm PST
								</p>
							</div>
						</div>

						{/* Address */}
						<div className="flex items-start gap-4">
							<div className="p-2 rounded-lg bg-primary/10 flex-shrink-0">
								<MapPin className="h-5 w-5 text-primary" />
							</div>
							<div>
								<h3 className="font-semibold mb-1">Address</h3>
								<address className="text-muted-foreground not-italic text-sm">
									TBD <br />
								</address>
							</div>
						</div>
					</CardContent>
				</Card>
			</div>
		</div>
	);
}