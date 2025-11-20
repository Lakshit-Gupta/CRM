import { Outfit } from 'next/font/google';
import './globals.css';

import { SidebarProvider } from '@/context/SidebarContext';
import { ThemeProvider } from '@/context/ThemeContext';
import { TeamMembersProvider } from '@/context/TeamMembersContext';
import { SearchProvider } from '@/context/SearchContext';

const outfit = Outfit({
  subsets: ["latin"],
});

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${outfit.className} dark:bg-gray-900`}>
        <ThemeProvider>
          <TeamMembersProvider>
            <SearchProvider>
              <SidebarProvider>{children}</SidebarProvider>
            </SearchProvider>
          </TeamMembersProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
