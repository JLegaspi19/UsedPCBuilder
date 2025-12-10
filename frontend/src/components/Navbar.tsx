"use client";

import Logo from "@/components/Logo";
import { usePathname } from "next/navigation";
import Link from "next/link";
import { cn } from "@/lib/utils";
import { Button, buttonVariants } from "@/components/ui/button";
import { LogIn, UserRoundPlus, Menu, X, LogOut } from "lucide-react";
import { ThemeSwitcherButton } from "./ThemeSwitcherButton";
import { useState, useEffect } from "react";
import { isAuthenticated, logout } from "@/lib/auth";

const navList = [
	{ label: "Home", link: "/" },
	{ label: "Parts", link: "/parts" },
	{ label: "Builds", link: "/builds" },
	{ label: "Support", link: "/support" },
];

interface NavbarItemProps {
	readonly link: string;
	readonly label: string;
	readonly clickCallBack?: () => void;
	readonly isMobile?: boolean;
}

export function Navbar() {
	const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
	const [isLoggedIn, setIsLoggedIn] = useState(false);

	useEffect(() => {
		setIsLoggedIn(isAuthenticated());
	}, []);

	const handleLogout = () => {
		logout();
	};

	return (
		<>
			{/* Desktop Navbar */}
			<div className="hidden border-separate border-b bg-secondary lg:block">
				<nav className="relative flex items-center h-[80px] px-8">
					{/* Logo - Far Left with fixed width to prevent collision */}
					<div className="flex items-center flex-shrink-0 min-w-fit pr-4">
						<Logo />
					</div>

					{/* Centered Navigation */}
					<div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 flex h-full items-center gap-1">
						{navList.map((item) => (
							<NavbarItem
								key={item.link}
								link={item.link}
								label={item.label}
							/>
						))}
					</div>

					{/* Right Side Actions - Far Right */}
					<div className="flex items-center gap-2 ml-auto flex-shrink-0">
						{isLoggedIn ? (
							<>
								<Button 
									variant={"ghost"} 
									className="cursor-pointer"
									onClick={handleLogout}
								>
									<LogOut className="mr-2 h-4 w-4" />
									Sign Out
								</Button>
							</>
						) : (
							<>
								<Link href="/sign-in" className="cursor-pointer">
									<Button variant={"ghost"} className="cursor-pointer">
										<LogIn className="mr-2 h-4 w-4" />
										Sign In
									</Button>
								</Link>
								<Link href="/sign-up" className="cursor-pointer">
									<Button variant={"default"} className="cursor-pointer">
										<UserRoundPlus className="mr-2 h-4 w-4" />
										Sign Up
									</Button>
								</Link>
							</>
						)}
						<ThemeSwitcherButton />
					</div>
				</nav>
			</div>

			{/* Mobile Navbar */}
			<div className="border-separate border-b bg-secondary lg:hidden">
				<nav className="flex items-center justify-between h-[60px] px-4">
					<div className="flex-shrink-0">
						<Logo />
					</div>
					
					<div className="flex items-center gap-2 flex-shrink-0">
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
									isMobile={true}
								/>
							))}
							<div className="flex flex-col gap-2 pt-4 border-t mt-2">
								{isLoggedIn ? (
									<>
										<Button 
											variant="outline" 
											className="w-full justify-start cursor-pointer"
											onClick={() => {
												handleLogout();
												setMobileMenuOpen(false);
											}}
										>
											<LogOut className="mr-2 h-4 w-4" />
											Sign Out
										</Button>
									</>
								) : (
									<>
										<Link href="/sign-in" onClick={() => setMobileMenuOpen(false)} className="cursor-pointer">
											<Button variant="outline" className="w-full justify-start cursor-pointer">
												<LogIn className="mr-2 h-4 w-4" />
												Sign In
											</Button>
										</Link>
										<Link href="/sign-up" onClick={() => setMobileMenuOpen(false)} className="cursor-pointer">
											<Button variant="default" className="w-full justify-start cursor-pointer">
												<UserRoundPlus className="mr-2 h-4 w-4" />
												Sign Up
											</Button>
										</Link>
									</>
								)}
							</div>
						</div>
					</div>
				)}
			</div>
		</>
	);
}

function NavbarItem({ link, label, clickCallBack, isMobile = false }: NavbarItemProps) {
	const pathname = usePathname();
	const isActive = pathname === link;
	
	if (isMobile) {
		return (
			<Link
				href={link}
				className={cn(
					"px-4 py-2 rounded-md text-base font-medium transition-colors",
					isActive 
						? "bg-primary text-primary-foreground" 
						: "text-muted-foreground hover:text-foreground hover:bg-accent"
				)}
				onClick={() => {
					if (clickCallBack) clickCallBack();
				}}
			>
				{label}
			</Link>
		);
	}
	
	return (
		<div className="relative flex items-center h-full">
			<Link
				href={link}
				className={cn(
					buttonVariants({ variant: "ghost" }),
					"h-full px-4 flex items-center text-base font-medium text-muted-foreground hover:text-foreground transition-colors whitespace-nowrap",
					isActive && "text-foreground"
				)}
				onClick={() => {
					if (clickCallBack) clickCallBack();
				}}
			>
				{label}
			</Link>
			{isActive && (
				<div className="absolute bottom-0 left-1/2 h-[3px] w-[80%] -translate-x-1/2 rounded-t-xl bg-primary" />
			)}
		</div>
	);
}