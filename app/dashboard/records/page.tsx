"use client"

import { medicalRecords } from "@/lib/mock-data"
import { useAuth } from "@/lib/auth-context"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"

export default function MedicalRecordsPage() {
  const { user } = useAuth()

  const userRecords = medicalRecords.filter((record) => record.patientId === user?.id)

  const recordTypes = [
    { type: "All Records", color: "bg-blue-100 text-blue-800" },
    { type: "Vital Signs", color: "bg-green-100 text-green-800" },
    { type: "Lab Work", color: "bg-purple-100 text-purple-800" },
    { type: "Immunization", color: "bg-orange-100 text-orange-800" },
  ]

  return (
    <div className="space-y-8 p-8">
      <div>
        <h1 className="text-3xl font-bold text-foreground">Medical Records</h1>
        <p className="mt-2 text-foreground/60">View and manage your health records</p>
      </div>

      {/* Filter by Type */}
      <div className="flex flex-wrap gap-2">
        {recordTypes.map((rt) => (
          <Button
            key={rt.type}
            variant="outline"
            className={`border-border bg-transparent text-foreground hover:bg-muted ${
              rt.type === "All Records" ? "border-primary bg-primary/10" : ""
            }`}
          >
            {rt.type}
          </Button>
        ))}
      </div>

      {/* Records List */}
      <div className="space-y-4">
        {userRecords.length > 0 ? (
          userRecords.map((record) => {
            const typeColors: { [key: string]: string } = {
              "Vital Signs": "bg-green-100 text-green-800",
              "Lab Work": "bg-purple-100 text-purple-800",
              Immunization: "bg-orange-100 text-orange-800",
            }

            return (
              <Card key={record.id} className="border-border hover:shadow-lg transition-shadow cursor-pointer">
                <CardContent className="pt-6">
                  <div className="flex flex-col gap-4 md:flex-row md:items-start md:justify-between">
                    <div className="flex-1">
                      <div className="mb-2 flex items-center gap-2">
                        <h3 className="text-lg font-semibold text-foreground">{record.title}</h3>
                        <Badge className={typeColors[record.type] || "bg-gray-100 text-gray-800"}>{record.type}</Badge>
                      </div>
                      <p className="text-sm text-foreground/60">📅 {new Date(record.date).toLocaleDateString()}</p>
                      <p className="mt-3 text-foreground">{record.content}</p>
                    </div>
                    <Button className="bg-primary text-primary-foreground hover:bg-primary/90 md:mt-0 md:flex-shrink-0">
                      View Details
                    </Button>
                  </div>
                </CardContent>
              </Card>
            )
          })
        ) : (
          <Card className="border-border">
            <CardContent className="py-12 text-center">
              <p className="text-lg text-foreground/60">No medical records available</p>
            </CardContent>
          </Card>
        )}
      </div>

      {/* Quick Health Summary */}
      <Card className="border-border bg-gradient-to-br from-primary/5 to-accent/5">
        <CardHeader>
          <CardTitle>Your Health Summary</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid gap-6 md:grid-cols-3">
            <div className="space-y-2">
              <p className="text-sm text-foreground/60">Latest Blood Pressure</p>
              <p className="text-2xl font-bold text-primary">120/80 mmHg</p>
              <p className="text-xs text-green-600">Normal</p>
            </div>
            <div className="space-y-2">
              <p className="text-sm text-foreground/60">Latest Cholesterol</p>
              <p className="text-2xl font-bold text-primary">190 mg/dL</p>
              <p className="text-xs text-green-600">Normal</p>
            </div>
            <div className="space-y-2">
              <p className="text-sm text-foreground/60">Vaccinations</p>
              <p className="text-2xl font-bold text-primary">3/3</p>
              <p className="text-xs text-green-600">Current</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
