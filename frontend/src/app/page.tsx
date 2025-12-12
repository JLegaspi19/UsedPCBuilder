"use client";

import { useState, useEffect } from "react";
import { ChevronLeft, ChevronRight, Cpu, DollarSign, Shield } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import Link from "next/link";

// Hero carousel images
const heroImages = [
	{
		url: "/images/hero-1.jpg",
		alt: "Custom Build",
		title: "Build Your Dream PC",
		subtitle: "Design and price your perfect PC"
	},
	{
		url: "/images/hero-2.jpg",
		alt: "Custom Build",
		title: "Save Big on Components",
		subtitle: "Browse new and used parts from trusted sellers"
	},
	{
		url: "/images/hero-3.jpg",
		alt: "Custom Build",
		title: "Real-time Pricing",
		subtitle: "Get the most up-to-date pricing on all components"
	},
    {
		url: "/images/hero-4.jpg",
		alt: "Custom Build",
		title: "Built by Enthusiasts, For Enthusiasts",
		subtitle: "We track the market, so you get the best deals"
	}
];

export default function HomePage() {
	const [currentSlide, setCurrentSlide] = useState(0);

	// Auto-advance slides every 5 seconds
	useEffect(() => {
		const timer = setInterval(() => {
			setCurrentSlide((prev) => (prev + 1) % heroImages.length);
		}, 5000);

		return () => clearInterval(timer);
	}, []);

	const nextSlide = () => {
		setCurrentSlide((prev) => (prev + 1) % heroImages.length);
	};

	const prevSlide = () => {
		setCurrentSlide((prev) => (prev - 1 + heroImages.length) % heroImages.length);
	};

	return (
		<div className="min-h-screen">
			{/* Hero Section with Carousel */}
			<section className="relative h-[80vh] bg-background overflow-hidden">
				{/* Carousel Images */}
				<div className="relative h-full w-full">
					{heroImages.map((image, index) => (
						<div
							key={index}
							className={`absolute inset-0 transition-opacity duration-1000 ${
								index === currentSlide ? "opacity-100" : "opacity-0"
							}`}
						>
							{/* Background Image */}
							<div 
								className="absolute inset-0 bg-cover bg-center"
								style={{ 
									backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)), url(${image.url})` 
								}}
							/>
							
							{/* Content Overlay */}
							<div className="relative h-full flex items-center justify-center text-center px-4">
								<div className="max-w-4xl text-white space-y-6">
									<h1 className="text-5xl md:text-7xl font-bold animate-fade-in">
										{image.title}
									</h1>
									<p className="text-xl md:text-2xl text-gray-200 animate-fade-in">
										{image.subtitle}
									</p>
									<div className="flex gap-4 justify-center animate-fade-in">
										<Link href="/parts">
											<Button size="lg" variant="default" className="text-lg px-8">
												Browse Parts
											</Button>
										</Link>
										<Link href="/builds">
											<Button size="lg" variant="outline" className="text-lg px-8 bg-white/10 hover:bg-white/20 text-white border-white">
												View Builds
											</Button>
										</Link>
									</div>
								</div>
							</div>
						</div>
					))}
				</div>

				{/* Navigation Arrows */}
				<button
					onClick={prevSlide}
					className="absolute left-4 top-1/2 -translate-y-1/2 p-2 rounded-full bg-white/20 hover:bg-white/30 backdrop-blur-sm transition-colors"
					aria-label="Previous slide"
				>
					<ChevronLeft className="h-8 w-8 text-white" />
				</button>
				<button
					onClick={nextSlide}
					className="absolute right-4 top-1/2 -translate-y-1/2 p-2 rounded-full bg-white/20 hover:bg-white/30 backdrop-blur-sm transition-colors"
					aria-label="Next slide"
				>
					<ChevronRight className="h-8 w-8 text-white" />
				</button>

				{/* Slide Indicators */}
				<div className="absolute bottom-8 left-1/2 -translate-x-1/2 flex gap-2">
					{heroImages.map((_, index) => (
						<button
							key={index}
							onClick={() => setCurrentSlide(index)}
							className={`h-2 rounded-full transition-all ${
								index === currentSlide 
									? "w-8 bg-white" 
									: "w-2 bg-white/50 hover:bg-white/75"
							}`}
							aria-label={`Go to slide ${index + 1}`}
						/>
					))}
				</div>
			</section>

			{/* Features Section */}
			<section className="container mx-auto px-4 py-20">
				<div className="text-center mb-12">
					<h2 className="text-3xl md:text-4xl font-bold mb-4">
						Why Choose UsedPCBuilder?
					</h2>
					<p className="text-muted-foreground text-lg max-w-2xl mx-auto">
						The most efective way to build your PC on a budget
					</p>
				</div>

				<div className="grid grid-cols-1 md:grid-cols-3 gap-8">
					{/* Feature 1 */}
					<Card>
						<CardContent className="pt-6">
							<div className="flex flex-col items-center text-center space-y-4">
								<div className="p-4 rounded-full bg-primary/10">
									<DollarSign className="h-8 w-8 text-primary" />
								</div>
								<h3 className="text-xl font-semibold">Best Prices</h3>
								<p className="text-muted-foreground">
									Compare prices across multiple marketplaces to find the best deals on new and used components
								</p>
							</div>
						</CardContent>
					</Card>

					{/* Feature 2 */}
					<Card>
						<CardContent className="pt-6">
							<div className="flex flex-col items-center text-center space-y-4">
								<div className="p-4 rounded-full bg-primary/10">
									<Shield className="h-8 w-8 text-primary" />
								</div>
								<h3 className="text-xl font-semibold">Verified and Trusted Sellers</h3>
								<p className="text-muted-foreground">
									All components listed come from trusted sellers/retailers with verified ratings and buyer protection
								</p>
							</div>
						</CardContent>
					</Card>

					{/* Feature 3 */}
					<Card>
						<CardContent className="pt-6">
							<div className="flex flex-col items-center text-center space-y-4">
								<div className="p-4 rounded-full bg-primary/10">
									<Cpu className="h-8 w-8 text-primary" />
								</div>
								<h3 className="text-xl font-semibold">Build for Any Budget</h3>
								<p className="text-muted-foreground">
									Build your ideal system at any price point with optimized component recommendations
								</p>
							</div>
						</CardContent>
					</Card>
				</div>
			</section>

			{/* Call to Action */}
			<section className="bg-muted py-20">
				<div className="container mx-auto px-4 text-center">
					<h2 className="text-3xl md:text-4xl font-bold mb-4">
						Ready to Build Your PC?
					</h2>
					<p className="text-lg mb-8 opacity-90">
						Start browsing thousands of quality components today
					</p>
					<Link href="/parts">
						<Button size="lg" variant="default" className="text-lg px-8">
							Get Started
						</Button>
					</Link>
				</div>
			</section>
		</div>
	);
}