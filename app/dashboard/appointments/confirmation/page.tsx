"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { doctors } from "@/lib/mock-data"

interface BookingData {
  doctorId: string
  date: string
  time: string
  notes: string
  bookedAt: string
}

export default function ConfirmationPage() {
  const router = useRouter()
  const [bookingData, setBookingData] = useState<BookingData | null>(null)
  const [doctor, setDoctor] = useState<(typeof doctors)[0] | null>(null)

  useEffect(() => {
    const data = localStorage.getItem("telemedicare_new_appointment")
    if (data) {
      const parsed = JSON.parse(data)
      setBookingData(parsed)
      const foundDoctor = doctors.find((d) => d.id === parsed.doctorId)
      setDoctor(foundDoctor || null)
    }
  }, [])

  if (!bookingData || !doctor) {
    return (
      <div className="flex h-full items-center justify-center p-8">
        <p className="text-foreground/60">Loading...</p>
      </div>
    )
  }

  return (
    <div className="space-y-8 p-8">
      <Card className="border-green-200 bg-green-50 dark:border-green-900/50 dark:bg-green-950/20">
        <CardContent className="pt-6">
          <div className="text-center">
            <div className="mb-4 text-5xl">✓</div>
            <h1 className="mb-2 text-2xl font-bold text-foreground">Appointment Booked Successfully!</h1>
            <p className="text-foreground/60">Your appointment has been confirmed</p>
          </div>
        </CardContent>
      </Card>

      <Card className="border-border">
        <CardContent className="pt-6 space-y-6">
          <div>
            <h2 className="mb-4 text-xl font-bold text-foreground">Appointment Details</h2>

            <div className="space-y-4">
              <div className="space-y-2 border-b border-border pb-4">
                <p className="text-sm text-foreground/60">Doctor</p>
                <p className="font-semibold text-foreground">{doctor.name}</p>
                <p className="text-sm text-accent">{doctor.specialty}</p>
              </div>

              <div className="space-y-2 border-b border-border pb-4">
                <p className="text-sm text-foreground/60">Date & Time</p>
                <p className="font-semibold text-foreground">
                  📅 {new Date(bookingData.date).toLocaleDateString()} at {bookingData.time}
                </p>
              </div>

              <div className="space-y-2 border-b border-border pb-4">
                <p className="text-sm text-foreground/60">Appointment Cost</p>
                <p className="font-semibold text-primary">${doctor.hourlyRate}</p>
              </div>

              {bookingData.notes && (
                <div className="space-y-2">
                  <p className="text-sm text-foreground/60">Your Notes</p>
                  <p className="text-foreground">{bookingData.notes}</p>
                </div>
              )}
            </div>
          </div>

          <div className="space-y-3 rounded-lg bg-muted p-4">
            <p className="font-semibold text-foreground">Next Steps</p>
            <ul className="space-y-2 text-sm text-foreground/60">
              <li>✓ A confirmation email will be sent to your registered email</li>
              <li>✓ You will receive a reminder 24 hours before your appointment</li>
              <li>✓ Join the video call 5 minutes before your scheduled time</li>
              <li>✓ Have your medical history ready if applicable</li>
            </ul>
          </div>

          <div className="flex gap-3">
            <Button
              onClick={() => router.push("/dashboard/appointments")}
              className="flex-1 bg-primary text-primary-foreground hover:bg-primary/90"
            >
              View All Appointments
            </Button>
            <Button
              onClick={() => router.push("/dashboard")}
              variant="outline"
              className="flex-1 border-border bg-transparent text-foreground"
            >
              Back to Dashboard
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
