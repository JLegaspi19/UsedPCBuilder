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
	FieldDescription,
	FieldError,
	FieldGroup,
	FieldLabel,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";
import { Spinner } from "./ui/spinner";
import { useMutation } from "@tanstack/react-query";
import { authApi } from "@/lib/api";

const formSchema = z
	.object({
		email: z.email({ message: "Invalid email address" }),
		password: z
			.string()
			.min(8, { message: "Password must be at least 8 characters long" }),
		confirmPassword: z.string(),
	})
	.refine((data) => data.password === data.confirmPassword, {
		message: "Passwords do not match",
		path: ["confirmPassword"],
	});

export function RegisterForm() {
	const router = useRouter();

	const form = useForm<z.infer<typeof formSchema>>({
		resolver: zodResolver(formSchema),
		defaultValues: {
			email: "",
			password: "",
			confirmPassword: "",
		},
	});

	const mutation = useMutation({
		mutationFn: ({ email, password }: { email: string; password: string }) =>
			authApi.register(email, password),
		onSuccess: () => {
			toast.success("Registration successful! Please sign in.");
			form.reset();
			router.push("/sign-in");
		},
		onError: (error) => {
			toast.error(error.message || "Registration failed");
		},
	});

	function onSubmit(data: z.infer<typeof formSchema>) {
		mutation.mutate({ email: data.email, password: data.password });
	}

	return (
		<Card className="w-full sm:max-w-md">
			<CardHeader>
				<CardTitle>Register</CardTitle>
				<CardDescription>
					Create an account to get started with our services.
				</CardDescription>
			</CardHeader>
			<CardContent>
				<form
					id="form-register"
					onSubmit={form.handleSubmit(onSubmit)}
				>
					<FieldGroup>
						<Controller
							name="email"
							control={form.control}
							render={({ field, fieldState }) => (
								<Field data-invalid={fieldState.invalid}>
									<FieldLabel htmlFor="form-register-email">E-mail</FieldLabel>
									<Input
										{...field}
										id="form-register-email"
										aria-invalid={fieldState.invalid}
										placeholder="Enter your email"
										autoComplete="off"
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
									<FieldLabel htmlFor="form-register-password">
										Password
									</FieldLabel>
									<Input
										{...field}
										aria-invalid={fieldState.invalid}
										id="form-register-password"
										placeholder="Enter your password"
										autoComplete="off"
										type="password"
									/>

									<FieldDescription>
										Must be at least 8 characters long.
									</FieldDescription>
									{fieldState.invalid && (
										<FieldError errors={[fieldState.error]} />
									)}
								</Field>
							)}
						/>
						<Controller
							name="confirmPassword"
							control={form.control}
							render={({ field, fieldState }) => (
								<Field data-invalid={fieldState.invalid}>
									<FieldLabel htmlFor="form-register-confirm-password">
										Confirm Password
									</FieldLabel>
									<Input
										{...field}
										aria-invalid={fieldState.invalid}
										id="form-register-confirm-password"
										placeholder="Confirm your password"
										autoComplete="off"
										type="password"
									/>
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
						form="form-register"
						disabled={mutation.isPending}
					>
						{mutation.isPending ? <Spinner /> : "Register"}
					</Button>
				</Field>
			</CardFooter>
		</Card>
	);
}
