import { Card, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import type { Appointment } from "@/lib/mock-data"
import Link from "next/link"

interface AppointmentCardProps {
  appointment: Appointment
}

export default function AppointmentCard({ appointment }: AppointmentCardProps) {
  const statusColors = {
    scheduled: "bg-blue-100 text-blue-800",
    completed: "bg-green-100 text-green-800",
    cancelled: "bg-red-100 text-red-800",
  }

  const isUpcoming = appointment.status === "scheduled"

  return (
    <Card className="border-border">
      <CardContent className="pt-6">
        <div className="mb-3 flex items-start justify-between">
          <h3 className="font-semibold text-foreground">{appointment.doctorName}</h3>
          <Badge className={statusColors[appointment.status] || "bg-gray-100 text-gray-800"}>
            {appointment.status.charAt(0).toUpperCase() + appointment.status.slice(1)}
          </Badge>
        </div>
        <div className="space-y-2 text-sm text-foreground/60">
          <div>
            📅 {new Date(appointment.date).toLocaleDateString()} at {appointment.time}
          </div>
          {appointment.notes && <div>📝 {appointment.notes}</div>}
        </div>
        {isUpcoming ? (
          <Link href={`/dashboard/appointments/${appointment.id}/call`}>
            <Button className="mt-4 w-full bg-primary text-primary-foreground hover:bg-primary/90">
              Join Video Call
            </Button>
          </Link>
        ) : (
          <Button className="mt-4 w-full bg-primary text-primary-foreground hover:bg-primary/90">View Details</Button>
        )}
      </CardContent>
    </Card>
  )
}
