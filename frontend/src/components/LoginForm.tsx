"use client";

import * as React from "react";
import { zodResolver } from "@hookform/resolvers/zod";
import { Controller, useForm } from "react-hook-form";
import { toast } from "sonner";
import * as z from "zod";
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
	Field,
	FieldError,
	FieldGroup,
	FieldLabel,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";
import { Spinner } from "./ui/spinner";
import { useMutation } from "@tanstack/react-query";
import { authApi } from "@/lib/api";

const formSchema = z.object({
	email: z.email({ message: "Invalid email address" }),
	password: z.string().min(1, { message: "Password is required" }),
});

export function LoginForm() {
	const router = useRouter();

	const form = useForm<z.infer<typeof formSchema>>({
		resolver: zodResolver(formSchema),
		defaultValues: {
			email: "",
			password: "",
		},
	});

	const mutation = useMutation({
		mutationFn: ({ email, password }: { email: string; password: string }) =>
			authApi.login(email, password),
		onSuccess: (data) => {
			localStorage.setItem("token", data.access_token);
			toast.success("Login successful!");
			form.reset();
			router.push("/");
			// Force page reload to update navbar after login
			window.location.href = "/";
		},
		onError: (error) => {
			toast.error(error.message || "Login failed");
		},
	});

	function onSubmit(data: z.infer<typeof formSchema>) {
		mutation.mutate({ email: data.email, password: data.password });
	}

	return (
		<Card className="w-full sm:max-w-md">
			<CardHeader>
				<CardTitle>Sign In</CardTitle>
				<CardDescription>
					Welcome back! Sign in to your account.
				</CardDescription>
			</CardHeader>
			<CardContent>
				<form
					id="form-login"
					onSubmit={form.handleSubmit(onSubmit)}
				>
					<FieldGroup>
						<Controller
							name="email"
							control={form.control}
							render={({ field, fieldState }) => (
								<Field data-invalid={fieldState.invalid}>
									<FieldLabel htmlFor="form-login-email">E-mail</FieldLabel>
									<Input
										{...field}
										id="form-login-email"
										aria-invalid={fieldState.invalid}
										placeholder="Enter your email"
										autoComplete="email"
									/>
									{fieldState.invalid && (
										<FieldError errors={[fieldState.error]} />
									)}
								</Field>
							)}
						/>
						<Controller
							name="password"
							control={form.control}
							render={({ field, fieldState }) => (
								<Field data-invalid={fieldState.invalid}>
									<FieldLabel htmlFor="form-login-password">
										Password
									</FieldLabel>
									<Input
										{...field}
										aria-invalid={fieldState.invalid}
										id="form-login-password"
										placeholder="Enter your password"
										autoComplete="current-password"
										type="password"
									/>
									{fieldState.invalid && (
										<FieldError errors={[fieldState.error]} />
									)}
								</Field>
							)}
						/>
					</FieldGroup>
				</form>
			</CardContent>
			<CardFooter>
				<Field orientation="horizontal">
					<Button
						type="button"
						variant="outline"
						onClick={() => form.reset()}
					>
						Reset
					</Button>
					<Button
						type="submit"
						form="form-login"
						disabled={mutation.isPending}
					>
						{mutation.isPending ? <Spinner /> : "Sign In"}
					</Button>
				</Field>
			</CardFooter>
		</Card>
	);
}
