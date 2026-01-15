"use client"

import { useState, useMemo } from "react"
import { doctors } from "@/lib/mock-data"
import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import DoctorCard from "@/components/doctors/doctor-card"

export default function DoctorsPage() {
  const [searchTerm, setSearchTerm] = useState("")
  const [selectedSpecialty, setSelectedSpecialty] = useState("all")

  // Get unique specialties
  const specialties = ["all", ...new Set(doctors.map((d) => d.specialty))]

  // Filter doctors based on search and specialty
  const filteredDoctors = useMemo(() => {
    return doctors.filter((doctor) => {
      const matchesSearch =
        doctor.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        doctor.specialty.toLowerCase().includes(searchTerm.toLowerCase())
      const matchesSpecialty = selectedSpecialty === "all" || doctor.specialty === selectedSpecialty
      return matchesSearch && matchesSpecialty
    })
  }, [searchTerm, selectedSpecialty])

  return (
    <div className="space-y-8 p-8">
      <div>
        <h1 className="text-3xl font-bold text-foreground">Find a Doctor</h1>
        <p className="mt-2 text-foreground/60">Search and book appointments with qualified healthcare professionals</p>
      </div>

      {/* Search and Filter Section */}
      <div className="space-y-4">
        <div className="flex gap-4">
          <Input
            type="text"
            placeholder="Search by doctor name or specialty..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="flex-1 bg-input"
          />
        </div>

        {/* Specialty Filter */}
        <div className="flex flex-wrap gap-2">
          {specialties.map((specialty) => (
            <Button
              key={specialty}
              onClick={() => setSelectedSpecialty(specialty)}
              className={
                selectedSpecialty === specialty
                  ? "bg-primary text-primary-foreground"
                  : "bg-card text-foreground hover:bg-muted border border-border"
              }
            >
              {specialty === "all" ? "All Specialties" : specialty}
            </Button>
          ))}
        </div>
      </div>

      {/* Results Count */}
      <div>
        <p className="text-sm text-foreground/60">{filteredDoctors.length} doctors available</p>
      </div>

      {/* Doctors Grid */}
      {filteredDoctors.length > 0 ? (
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
          {filteredDoctors.map((doctor) => (
            <DoctorCard key={doctor.id} doctor={doctor} />
          ))}
        </div>
      ) : (
        <Card className="border-border">
          <CardContent className="py-12 text-center">
            <p className="text-lg text-foreground/60">No doctors found matching your criteria</p>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
