"use client"

import { useState } from "react"
import { doctors } from "@/lib/mock-data"
import { useSearchParams, useRouter } from "next/navigation"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"
import { useAuth } from "@/lib/auth-context"

export default function BookingWizard() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const { user } = useAuth()
  const [step, setStep] = useState(1)
  const [selectedDoctor, setSelectedDoctor] = useState<string | null>(searchParams.get("doctorId") || null)
  const [selectedDate, setSelectedDate] = useState("")
  const [selectedTime, setSelectedTime] = useState("")
  const [notes, setNotes] = useState("")

  const doctor = doctors.find((d) => d.id === selectedDoctor)

  // Generate available dates (next 30 days)
  const generateDates = () => {
    const dates = []
    for (let i = 1; i <= 30; i++) {
      const date = new Date()
      date.setDate(date.getDate() + i)
      dates.push(date.toISOString().split("T")[0])
    }
    return dates
  }

  // Generate available times
  const timeSlots = ["9:00 AM", "9:30 AM", "10:00 AM", "10:30 AM", "2:00 PM", "2:30 PM", "3:00 PM", "3:30 PM"]

  const handleBooking = async () => {
    if (!selectedDoctor || !selectedDate || !selectedTime) {
      alert("Please fill in all required fields")
      return
    }

    // Simulate booking
    setTimeout(() => {
      localStorage.setItem(
        "telemedicare_new_appointment",
        JSON.stringify({
          doctorId: selectedDoctor,
          date: selectedDate,
          time: selectedTime,
          notes,
          bookedAt: new Date().toISOString(),
        }),
      )
      router.push("/dashboard/appointments/confirmation")
    }, 500)
  }

  return (
    <div className="space-y-8 p-8">
      <div>
        <h1 className="text-3xl font-bold text-foreground">Book an Appointment</h1>
        <p className="mt-2 text-foreground/60">Follow these steps to schedule your visit</p>
      </div>

      {/* Progress Indicator */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          {[1, 2, 3, 4].map((s) => (
            <div key={s} className="flex items-center gap-4">
              <div
                className={`flex h-10 w-10 items-center justify-center rounded-full font-semibold transition-colors ${
                  step >= s ? "bg-primary text-primary-foreground" : "bg-muted text-foreground/60"
                }`}
              >
                {s}
              </div>
              {s < 4 && <div className={`h-1 w-16 ${step > s ? "bg-primary" : "bg-border"}`}></div>}
            </div>
          ))}
        </div>
      </div>

      {/* Step 1: Select Doctor */}
      {step === 1 && (
        <Card className="border-border">
          <CardHeader>
            <CardTitle>Step 1: Select a Doctor</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {doctors.map((doc) => (
                <div
                  key={doc.id}
                  onClick={() => {
                    setSelectedDoctor(doc.id)
                    setStep(2)
                  }}
                  className={`flex cursor-pointer items-center gap-4 rounded-lg border-2 p-4 transition-all ${
                    selectedDoctor === doc.id ? "border-primary bg-primary/5" : "border-border hover:border-primary/50"
                  }`}
                >
                  <Avatar className="h-12 w-12">
                    <AvatarImage src={doc.avatar || "/placeholder.svg"} alt={doc.name} />
                    <AvatarFallback className="bg-primary text-primary-foreground">{doc.name.charAt(0)}</AvatarFallback>
                  </Avatar>
                  <div className="flex-1">
                    <h3 className="font-semibold text-foreground">{doc.name}</h3>
                    <p className="text-sm text-accent">{doc.specialty}</p>
                    <p className="text-xs text-foreground/60">
                      ⭐ {doc.rating} • ${doc.hourlyRate}/hr
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Step 2: Select Date */}
      {step === 2 && doctor && (
        <Card className="border-border">
          <CardHeader>
            <CardTitle>Step 2: Select Date</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-sm text-foreground/60">Selected: {doctor.name}</p>
            <div className="grid grid-cols-4 gap-2 md:grid-cols-7">
              {generateDates()
                .slice(0, 14)
                .map((date) => {
                  const dateObj = new Date(date)
                  return (
                    <button
                      key={date}
                      onClick={() => {
                        setSelectedDate(date)
                        setStep(3)
                      }}
                      className={`rounded-lg border-2 p-3 text-center text-sm font-medium transition-all ${
                        selectedDate === date
                          ? "border-primary bg-primary text-primary-foreground"
                          : "border-border hover:border-primary/50"
                      }`}
                    >
                      <div className="text-xs text-foreground/60">
                        {dateObj.toLocaleDateString("en-US", { weekday: "short" })}
                      </div>
                      <div>{dateObj.getDate()}</div>
                    </button>
                  )
                })}
            </div>
            <Button
              onClick={() => setStep(1)}
              variant="outline"
              className="border-border bg-transparent text-foreground"
            >
              Back
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Step 3: Select Time */}
      {step === 3 && doctor && (
        <Card className="border-border">
          <CardHeader>
            <CardTitle>Step 3: Select Time</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-sm text-foreground/60">
              Selected: {doctor.name} • {new Date(selectedDate).toLocaleDateString()}
            </p>
            <div className="grid grid-cols-2 gap-2 md:grid-cols-4">
              {timeSlots.map((time) => (
                <button
                  key={time}
                  onClick={() => {
                    setSelectedTime(time)
                    setStep(4)
                  }}
                  className={`rounded-lg border-2 p-3 font-medium transition-all ${
                    selectedTime === time
                      ? "border-primary bg-primary text-primary-foreground"
                      : "border-border hover:border-primary/50"
                  }`}
                >
                  {time}
                </button>
              ))}
            </div>
            <Button
              onClick={() => setStep(2)}
              variant="outline"
              className="border-border bg-transparent text-foreground"
            >
              Back
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Step 4: Confirm Booking */}
      {step === 4 && doctor && (
        <Card className="border-border">
          <CardHeader>
            <CardTitle>Step 4: Confirm Booking</CardTitle>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="space-y-4 rounded-lg bg-muted p-4">
              <div className="space-y-2">
                <p className="text-sm text-foreground/60">Doctor</p>
                <div className="flex items-center gap-3">
                  <Avatar className="h-12 w-12">
                    <AvatarImage src={doctor.avatar || "/placeholder.svg"} alt={doctor.name} />
                    <AvatarFallback className="bg-primary text-primary-foreground">
                      {doctor.name.charAt(0)}
                    </AvatarFallback>
                  </Avatar>
                  <div>
                    <p className="font-semibold text-foreground">{doctor.name}</p>
                    <p className="text-sm text-accent">{doctor.specialty}</p>
                  </div>
                </div>
              </div>

              <div className="space-y-2 border-t border-border pt-4">
                <p className="text-sm text-foreground/60">Date & Time</p>
                <p className="font-semibold text-foreground">
                  📅 {new Date(selectedDate).toLocaleDateString()} at {selectedTime}
                </p>
              </div>

              <div className="space-y-2 border-t border-border pt-4">
                <p className="text-sm text-foreground/60">Cost</p>
                <p className="font-semibold text-primary">${doctor.hourlyRate}</p>
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-foreground">Notes (Optional)</label>
              <textarea
                value={notes}
                onChange={(e) => setNotes(e.target.value)}
                placeholder="Any specific concerns or questions for the doctor?"
                className="w-full rounded-lg border border-border bg-input p-3 text-foreground placeholder:text-foreground/40 focus:outline-none focus:ring-2 focus:ring-primary"
                rows={4}
              />
            </div>

            <div className="flex gap-3">
              <Button
                onClick={() => setStep(3)}
                variant="outline"
                className="flex-1 border-border bg-transparent text-foreground"
              >
                Back
              </Button>
              <Button onClick={handleBooking} className="flex-1 bg-primary text-primary-foreground hover:bg-primary/90">
                Confirm Booking
              </Button>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
