"use client"

import { Suspense } from "react"
import BookingWizard from "@/components/appointments/booking-wizard"

function BookingContent() {
  return <BookingWizard />
}

export default function BookAppointmentPage() {
  return (
    <Suspense fallback={null}>
      <BookingContent />
    </Suspense>
  )
}
