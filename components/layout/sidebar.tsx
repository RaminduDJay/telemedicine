"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { useAuth } from "@/lib/auth-context"
import { Button } from "@/components/ui/button"
import { cn } from "@/lib/utils"

const navigationItems = [
  { href: "/dashboard", label: "Dashboard", icon: "📊" },
  { href: "/dashboard/doctors", label: "Find Doctors", icon: "👨‍⚕️" },
  { href: "/dashboard/appointments", label: "Appointments", icon: "📅" },
  { href: "/dashboard/messages", label: "Messages", icon: "💬" },
  { href: "/dashboard/records", label: "Medical Records", icon: "📄" },
  { href: "/dashboard/profile", label: "Profile", icon: "👤" },
]

export default function Sidebar() {
  const pathname = usePathname()
  const { logout } = useAuth()

  return (
    <div className="w-64 border-r border-border bg-sidebar">
      <div className="flex h-full flex-col">
        <div className="border-b border-sidebar-border px-6 py-6">
          <Link href="/dashboard" className="flex items-center gap-2">
            <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary">
              <span className="text-lg font-bold text-primary-foreground">T</span>
            </div>
            <span className="text-lg font-bold text-sidebar-foreground">TelemediCare</span>
          </Link>
        </div>

        <nav className="flex-1 space-y-2 px-4 py-6">
          {navigationItems.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-3 rounded-lg px-4 py-2.5 text-sm font-medium transition-colors",
                pathname === item.href
                  ? "bg-sidebar-primary text-sidebar-primary-foreground"
                  : "text-sidebar-foreground hover:bg-sidebar-accent hover:text-sidebar-accent-foreground",
              )}
            >
              <span className="text-base">{item.icon}</span>
              {item.label}
            </Link>
          ))}
        </nav>

        <div className="border-t border-sidebar-border p-4">
          <Button
            onClick={logout}
            variant="outline"
            className="w-full text-sidebar-foreground hover:bg-sidebar-accent bg-transparent"
          >
            Sign Out
          </Button>
        </div>
      </div>
    </div>
  )
}
