export const metadata = {
  title: "Task Manager",
  description: "A simple full-stack task manager",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
