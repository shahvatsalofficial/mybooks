import { cva, type VariantProps } from "class-variance-authority";

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-lg font-semibold focus-visible:outline-2",
  {
    variants: {
      intent: {
        primary: "bg-accent-primary text-text-primary hover:opacity-90",
        secondary: "bg-bg-surface text-text-primary border border-accent-lime",
      },
      size: { sm: "px-3 py-1.5 text-sm", md: "px-4 py-2 text-base" },
    },
    defaultVariants: { intent: "primary", size: "md" },
  }
);
