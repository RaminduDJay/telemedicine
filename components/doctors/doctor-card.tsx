import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"
import type { Doctor } from "@/lib/mock-data"
import Link from "next/link"

interface DoctorCardProps {
  doctor: Doctor
}

export default function DoctorCard({ doctor }: DoctorCardProps) {
  return (
    <Card className="border-border hover:shadow-lg transition-shadow">
      <CardContent className="pt-6">
        <div className="mb-4 flex flex-col items-center text-center">
          <Avatar className="mb-3 h-16 w-16">
            <AvatarImage src={doctor.avatar || "/placeholder.svg"} alt={doctor.name} />
            <AvatarFallback className="bg-primary text-primary-foreground">{doctor.name.charAt(0)}</AvatarFallback>
          </Avatar>
          <h3 className="font-semibold text-foreground">{doctor.name}</h3>
          <p className="text-sm text-accent">{doctor.specialty}</p>
        </div>

        <div className="mb-4 space-y-2 text-sm">
          <div className="flex items-center justify-between">
            <span className="text-foreground/60">Experience</span>
            <span className="font-medium text-foreground">{doctor.experience} years</span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-foreground/60">Rating</span>
            <span className="font-medium text-foreground">
              ⭐ {doctor.rating} ({doctor.reviewCount})
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-foreground/60">Rate</span>
            <span className="font-medium text-primary">${doctor.hourlyRate}/hr</span>
          </div>
        </div>

        <Link href={`/dashboard/doctors/${doctor.id}`}>
          <Button className="w-full bg-primary text-primary-foreground hover:bg-primary/90">View Profile</Button>
        </Link>
      </CardContent>
    </Card>
  )
}
