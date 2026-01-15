// Mock data for telemedicine platform
export interface User {
  id: string
  name: string
  email: string
  avatar?: string
  role: "patient" | "doctor"
}

export interface Doctor {
  id: string
  name: string
  specialty: string
  avatar: string
  rating: number
  reviewCount: number
  experience: number
  hourlyRate: number
  availability: string[]
  bio: string
}

export interface Appointment {
  id: string
  patientId: string
  doctorId: string
  doctorName: string
  date: string
  time: string
  status: "scheduled" | "completed" | "cancelled"
  notes?: string
}

export interface Message {
  id: string
  senderId: string
  senderName: string
  receiverId: string
  content: string
  timestamp: Date
  read: boolean
}

export interface MedicalRecord {
  id: string
  patientId: string
  title: string
  date: string
  type: string
  content: string
}

export const currentUser: User = {
  id: "1",
  name: "Sarah Johnson",
  email: "sarah.johnson@example.com",
  avatar: "/woman-doctor-avatar.png",
  role: "patient",
}

export const doctors: Doctor[] = [
  {
    id: "1",
    name: "Dr. Michael Chen",
    specialty: "General Practice",
    avatar: "/male-doctor.png",
    rating: 4.9,
    reviewCount: 284,
    experience: 12,
    hourlyRate: 40,
    availability: ["Mon-Fri 9AM-5PM", "Sat 10AM-2PM"],
    bio: "Experienced general practitioner with a focus on preventive care and patient education.",
  },
  {
    id: "2",
    name: "Dr. Emily Rodriguez",
    specialty: "Cardiology",
    avatar: "/female-doctor-cardiology.jpg",
    rating: 4.8,
    reviewCount: 156,
    experience: 15,
    hourlyRate: 60,
    availability: ["Mon-Thu 10AM-6PM", "Fri 9AM-3PM"],
    bio: "Board-certified cardiologist specializing in preventive cardiology and cardiac rehabilitation.",
  },
  {
    id: "3",
    name: "Dr. James Wilson",
    specialty: "Dermatology",
    avatar: "/male-dermatologist.jpg",
    rating: 4.7,
    reviewCount: 312,
    experience: 10,
    hourlyRate: 50,
    availability: ["Tue-Sat 11AM-7PM"],
    bio: "Dermatologist with expertise in both medical and cosmetic dermatology treatments.",
  },
  {
    id: "4",
    name: "Dr. Lisa Anderson",
    specialty: "Psychiatry",
    avatar: "/female-psychiatrist.jpg",
    rating: 4.9,
    reviewCount: 201,
    experience: 18,
    hourlyRate: 55,
    availability: ["Mon-Fri 9AM-6PM"],
    bio: "Licensed psychiatrist specializing in anxiety, depression, and stress management.",
  },
  {
    id: "5",
    name: "Dr. Robert Taylor",
    specialty: "Orthopedics",
    avatar: "/male-orthopedic-surgeon.jpg",
    rating: 4.8,
    reviewCount: 189,
    experience: 14,
    hourlyRate: 65,
    availability: ["Mon-Wed 8AM-4PM", "Thu-Fri 10AM-6PM"],
    bio: "Orthopedic specialist with expertise in sports medicine and joint replacement.",
  },
  {
    id: "6",
    name: "Dr. Patricia Martinez",
    specialty: "Pediatrics",
    avatar: "/female-pediatrician.png",
    rating: 4.9,
    reviewCount: 267,
    experience: 11,
    hourlyRate: 45,
    availability: ["Mon-Fri 9AM-5PM", "Sat 10AM-1PM"],
    bio: "Dedicated pediatrician committed to providing compassionate care for children of all ages.",
  },
]

export const appointments: Appointment[] = [
  {
    id: "1",
    patientId: "1",
    doctorId: "1",
    doctorName: "Dr. Michael Chen",
    date: "2026-01-18",
    time: "2:00 PM",
    status: "scheduled",
    notes: "Annual checkup",
  },
  {
    id: "2",
    patientId: "1",
    doctorId: "2",
    doctorName: "Dr. Emily Rodriguez",
    date: "2026-02-15",
    time: "10:00 AM",
    status: "scheduled",
    notes: "Heart health consultation",
  },
  {
    id: "3",
    patientId: "1",
    doctorId: "3",
    doctorName: "Dr. James Wilson",
    date: "2025-12-20",
    time: "3:00 PM",
    status: "completed",
    notes: "Skin consultation",
  },
]

export const messages: Message[] = [
  {
    id: "1",
    senderId: "doctor-1",
    senderName: "Dr. Michael Chen",
    receiverId: "1",
    content:
      "Hi Sarah, just checking in on how you felt after our last appointment. Let me know if you have any questions!",
    timestamp: new Date(Date.now() - 2 * 60 * 60 * 1000),
    read: true,
  },
  {
    id: "2",
    senderId: "1",
    senderName: "Sarah Johnson",
    receiverId: "doctor-1",
    content: "Thanks Dr. Chen! I am feeling much better. The medication is working well.",
    timestamp: new Date(Date.now() - 1.5 * 60 * 60 * 1000),
    read: true,
  },
]

export const medicalRecords: MedicalRecord[] = [
  {
    id: "1",
    patientId: "1",
    title: "Blood Pressure Reading",
    date: "2026-01-10",
    type: "Vital Signs",
    content: "Systolic: 120 mmHg, Diastolic: 80 mmHg - Normal",
  },
  {
    id: "2",
    patientId: "1",
    title: "Lab Results",
    date: "2025-12-15",
    type: "Lab Work",
    content: "Cholesterol levels: Total 190 mg/dL - Normal",
  },
  {
    id: "3",
    patientId: "1",
    title: "Vaccination Record",
    date: "2025-11-20",
    type: "Immunization",
    content: "Flu vaccine administered - Lot #: FLU2025001",
  },
]
