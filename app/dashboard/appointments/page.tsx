"use client"

import { appointments } from "@/lib/mock-data"
import { useAuth } from "@/lib/auth-context"
import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import AppointmentCard from "@/components/appointments/appointment-card"
import Link from "next/link"

export default function AppointmentsPage() {
  const { user } = useAuth()

  const userAppointments = appointments.filter((apt) => apt.patientId === user?.id)
  const upcomingAppointments = userAppointments.filter((apt) => apt.status === "scheduled")
  const completedAppointments = userAppointments.filter((apt) => apt.status === "completed")

  return (
    <div className="space-y-8 p-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-foreground">My Appointments</h1>
          <p className="mt-2 text-foreground/60">View and manage all your appointments</p>
        </div>
        <Link href="/dashboard/appointments/book">
          <Button className="bg-primary text-primary-foreground hover:bg-primary/90">Book New Appointment</Button>
        </Link>
      </div>

      {/* Upcoming Appointments */}
      <div>
        <h2 className="mb-4 text-xl font-bold text-foreground">Upcoming</h2>
        {upcomingAppointments.length > 0 ? (
          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            {upcomingAppointments.map((appointment) => (
              <AppointmentCard key={appointment.id} appointment={appointment} />
            ))}
          </div>
        ) : (
          <Card className="border-border bg-card/50">
            <CardContent className="py-8 text-center">
              <p className="text-foreground/60">No upcoming appointments</p>
            </CardContent>
          </Card>
        )}
      </div>

      {/* Completed Appointments */}
      <div>
        <h2 className="mb-4 text-xl font-bold text-foreground">Completed</h2>
        {completedAppointments.length > 0 ? (
          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            {completedAppointments.map((appointment) => (
              <AppointmentCard key={appointment.id} appointment={appointment} />
            ))}
          </div>
        ) : (
          <Card className="border-border bg-card/50">
            <CardContent className="py-8 text-center">
              <p className="text-foreground/60">No completed appointments yet</p>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}
