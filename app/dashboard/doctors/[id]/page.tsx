"use client"

import { doctors } from "@/lib/mock-data"
import { useParams } from "next/navigation"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"
import { Badge } from "@/components/ui/badge"
import Link from "next/link"

export default function DoctorProfilePage() {
  const params = useParams()
  const doctorId = params.id as string
  const doctor = doctors.find((d) => d.id === doctorId)

  if (!doctor) {
    return (
      <div className="space-y-8 p-8">
        <h1 className="text-3xl font-bold text-foreground">Doctor Not Found</h1>
      </div>
    )
  }

  return (
    <div className="space-y-8 p-8">
      {/* Doctor Header */}
      <div className="rounded-lg border border-border bg-card p-8">
        <div className="flex flex-col gap-6 md:flex-row">
          <Avatar className="h-32 w-32">
            <AvatarImage src={doctor.avatar || "/placeholder.svg"} alt={doctor.name} />
            <AvatarFallback className="bg-primary text-primary-foreground text-2xl">
              {doctor.name.charAt(0)}
            </AvatarFallback>
          </Avatar>

          <div className="flex flex-1 flex-col justify-between">
            <div>
              <h1 className="text-3xl font-bold text-foreground">{doctor.name}</h1>
              <p className="mt-1 text-lg text-primary font-semibold">{doctor.specialty}</p>
              <p className="mt-2 text-foreground/60">{doctor.bio}</p>
            </div>

            <div className="mt-4 flex gap-4">
              <Link href={`/dashboard/appointments/book?doctorId=${doctor.id}`}>
                <Button className="bg-primary text-primary-foreground hover:bg-primary/90">Book Appointment</Button>
              </Link>
              <Link href="/dashboard/messages">
                <Button variant="outline" className="border-border bg-transparent text-foreground hover:bg-muted">
                  Send Message
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        <Card className="border-border">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Experience</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-primary">{doctor.experience} years</div>
          </CardContent>
        </Card>

        <Card className="border-border">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Rating</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-primary">⭐ {doctor.rating}</div>
            <p className="mt-1 text-xs text-foreground/60">{doctor.reviewCount} reviews</p>
          </CardContent>
        </Card>

        <Card className="border-border">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Hourly Rate</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-primary">${doctor.hourlyRate}</div>
          </CardContent>
        </Card>

        <Card className="border-border">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium text-foreground/60">Availability</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-xs text-foreground/60">{doctor.availability[0]}</p>
          </CardContent>
        </Card>
      </div>

      {/* Availability Section */}
      <Card className="border-border">
        <CardHeader>
          <CardTitle>Availability</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          {doctor.availability.map((slot, index) => (
            <div key={index} className="flex items-center justify-between rounded-lg bg-muted p-3">
              <span className="font-medium text-foreground">📅 {slot}</span>
              <Badge variant="outline" className="border-primary text-primary">
                Available
              </Badge>
            </div>
          ))}
        </CardContent>
      </Card>

      {/* Reviews Section */}
      <Card className="border-border">
        <CardHeader>
          <CardTitle>Patient Reviews</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-4">
            {[1, 2, 3].map((review) => (
              <div key={review} className="border-b border-border pb-4 last:border-0">
                <div className="flex items-center justify-between">
                  <p className="font-medium text-foreground">Patient Review</p>
                  <span className="text-sm text-foreground/60">⭐ 5.0</span>
                </div>
                <p className="mt-2 text-sm text-foreground/60">
                  Excellent doctor, very professional and took time to listen to my concerns. Highly recommended!
                </p>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
