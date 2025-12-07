"use client";

import Logo from "@/components/Logo";
import { usePathname } from "next/navigation";
import Link from "next/link";
import { cn } from "@/lib/utils";
import { Button, buttonVariants } from "@/components/ui/button";
import { LogIn, UserRoundPlus, Menu, X } from "lucide-react";
import { ThemeSwitcherButton } from "./ThemeSwitcherButton";
import UserButton from "./UserButton";
import { useState } from "react";

const navList = [
	{ label: "Home", link: "/" },
	{ label: "Parts", link: "/parts" },
	{ label: "Builds", link: "/builds" },
	{ label: "About", link: "/about" },
	{ label: "Support", link: "/support" },
];

// Add this interface above the Navbar component
interface NavbarItemProps {
	readonly link: string;
	readonly label: string;
	readonly clickCallBack?: () => void;
}

export function Navbar() {
	const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

	return (
		<>
			{/* Desktop Navbar */}
			<div className="hidden border-separate border-b bg-secondary md:block">
				<nav className="relative flex items-center h-[80px] px-8">
					<div className="flex items-center gap-x-4">
						<Logo />

						<div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 flex h-full items-center gap-2">
							{navList.map((item) => (
								<NavbarItem
									key={item.link}
									link={item.link}
									label={item.label}
								/>
							))}
						</div>
					</div>
					<div className="flex items-center gap-2 ml-auto">
						<Link href="/sign-in">
							<Button variant={"ghost"}>
								<LogIn />
							</Button>
						</Link>
						<Link href="/sign-up">
							<Button variant={"ghost"}>
								<UserRoundPlus />
							</Button>
						</Link>
						<ThemeSwitcherButton />
						<UserButton />
					</div>
				</nav>
			</div>

			{/* Mobile Navbar */}
			<div className="border-separate border-b bg-secondary md:hidden">
				<nav className="flex items-center justify-between h-[60px] px-4">
					<Logo />
					
					<div className="flex items-center gap-2">
						<ThemeSwitcherButton />
						<Button
							variant="ghost"
							size="icon"
							onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
						>
							{mobileMenuOpen ? <X /> : <Menu />}
						</Button>
					</div>
				</nav>

				{/* Mobile Menu Dropdown */}
				{mobileMenuOpen && (
					<div className="border-t bg-background">
						<div className="flex flex-col space-y-1 p-4">
							{navList.map((item) => (
								<NavbarItem
									key={item.link}
									link={item.link}
									label={item.label}
									clickCallBack={() => setMobileMenuOpen(false)}
								/>
							))}
							<div className="flex flex-col gap-2 pt-4 border-t mt-2">
								<Link href="/sign-in" onClick={() => setMobileMenuOpen(false)}>
									<Button variant="outline" className="w-full justify-start">
										<LogIn className="mr-2" />
										Sign In
									</Button>
								</Link>
								<Link href="/sign-up" onClick={() => setMobileMenuOpen(false)}>
									<Button variant="default" className="w-full justify-start">
										<UserRoundPlus className="mr-2" />
										Sign Up
									</Button>
								</Link>
							</div>
						</div>
					</div>
				)}
			</div>
		</>
	);
}

function NavbarItem({ link, label, clickCallBack }: NavbarItemProps) {
	const pathname = usePathname();
	const isActive = pathname === link;
	return (
		<div className="relative flex items-center">
			<Link
				href={link}
				className={cn(
					buttonVariants({ variant: "ghost" }),
					"w-full justify-start text-lg text-muted-foreground hover:text-foreground",
					isActive && "text-foreground"
				)}
				onClick={() => {
					if (clickCallBack) clickCallBack();
				}}
			>
				{label}
			</Link>
			{isActive && (
				<div className="absolute -bottom-[2px] left-1/2 hidden h-[3px] w-[80%] -translate-x-1/2 rounded-xl bg-amber-500 md:block" />
			)}
		</div>
	);
}
