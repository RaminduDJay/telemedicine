"use client"

import { useAuth } from "@/lib/auth-context"
import { appointments, doctors } from "@/lib/mock-data"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import AppointmentCard from "@/components/appointments/appointment-card"
import DoctorCard from "@/components/doctors/doctor-card"
import Link from "next/link"

export default function DashboardPage() {
  const { user } = useAuth()

  const upcomingAppointments = appointments
    .filter((apt) => apt.status === "scheduled" && apt.patientId === user?.id)
    .slice(0, 3)

  const recommendedDoctors = doctors.slice(0, 4)

  return (
    <div className="space-y-8 p-8">
      <div>
        <h1 className="text-3xl font-bold text-foreground">Welcome back, {user?.name?.split(" ")[0]}</h1>
        <p className="mt-2 text-foreground/60">Manage your health and appointments</p>
      </div>

      {/* Quick Stats */}
      <div className="grid gap-4 md:grid-cols-3">
        <Card className="border-border bg-card">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Upcoming Appointments</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-primary">{upcomingAppointments.length}</div>
            <p className="mt-2 text-sm text-foreground/60">Scheduled for you</p>
          </CardContent>
        </Card>

        <Card className="border-border bg-card">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Medical Records</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-accent">8</div>
            <p className="mt-2 text-sm text-foreground/60">Available to review</p>
          </CardContent>
        </Card>

        <Card className="border-border bg-card">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Messages</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-secondary">2</div>
            <p className="mt-2 text-sm text-foreground/60">From your doctors</p>
          </CardContent>
        </Card>
      </div>

      {/* Upcoming Appointments */}
      <div>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-xl font-bold text-foreground">Upcoming Appointments</h2>
          <Link href="/dashboard/appointments">
            <Button variant="outline" className="text-primary hover:bg-primary/10 bg-transparent">
              View All
            </Button>
          </Link>
        </div>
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
              <Link href="/dashboard/doctors">
                <Button className="mt-4 bg-primary text-primary-foreground hover:bg-primary/90">
                  Book an Appointment
                </Button>
              </Link>
            </CardContent>
          </Card>
        )}
      </div>

      {/* Recommended Doctors */}
      <div>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-xl font-bold text-foreground">Recommended Doctors</h2>
          <Link href="/dashboard/doctors">
            <Button variant="outline" className="text-primary hover:bg-primary/10 bg-transparent">
              View All Doctors
            </Button>
          </Link>
        </div>
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {recommendedDoctors.map((doctor) => (
            <DoctorCard key={doctor.id} doctor={doctor} />
          ))}
        </div>
      </div>
    </div>
  )
}
