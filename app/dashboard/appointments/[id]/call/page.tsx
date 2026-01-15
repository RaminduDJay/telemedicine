"use client"

import { useState, useEffect } from "react"
import { appointments, doctors } from "@/lib/mock-data"
import { useParams } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"

export default function VideoCallPage() {
  const params = useParams()
  const appointmentId = params.id as string
  const appointment = appointments.find((a) => a.id === appointmentId)
  const doctor = appointment ? doctors.find((d) => d.id === appointment.doctorId) : null

  const [isVideoOn, setIsVideoOn] = useState(true)
  const [isMicOn, setIsMicOn] = useState(true)
  const [isScreenSharing, setIsScreenSharing] = useState(false)
  const [callDuration, setCallDuration] = useState(0)
  const [showChat, setShowChat] = useState(false)

  // Simulate call timer
  useEffect(() => {
    const timer = setInterval(() => {
      setCallDuration((prev) => prev + 1)
    }, 1000)
    return () => clearInterval(timer)
  }, [])

  const formatDuration = (seconds: number) => {
    const mins = Math.floor(seconds / 60)
    const secs = seconds % 60
    return `${mins.toString().padStart(2, "0")}:${secs.toString().padStart(2, "0")}`
  }

  if (!appointment || !doctor) {
    return (
      <div className="flex h-screen items-center justify-center bg-background">
        <p className="text-foreground/60">Appointment not found</p>
      </div>
    )
  }

  return (
    <div className="flex h-screen gap-4 bg-background p-4">
      {/* Main Video Area */}
      <div className="flex flex-1 flex-col gap-4">
        {/* Doctor Video Container */}
        <div className="relative flex-1 rounded-lg bg-black">
          {/* Doctor Avatar - placeholder for video */}
          <div className="flex h-full items-center justify-center">
            <div className="flex flex-col items-center gap-4">
              <Avatar className="h-24 w-24">
                <AvatarImage src={doctor.avatar || "/placeholder.svg"} alt={doctor.name} />
                <AvatarFallback className="bg-primary text-primary-foreground text-3xl">
                  {doctor.name.charAt(0)}
                </AvatarFallback>
              </Avatar>
              <div className="text-center">
                <p className="text-lg font-semibold text-white">{doctor.name}</p>
                <p className="text-sm text-gray-300">{doctor.specialty}</p>
              </div>
            </div>
          </div>

          {/* Call Status */}
          <div className="absolute top-4 right-4 rounded-lg bg-black/50 px-4 py-2 backdrop-blur">
            <p className="text-white font-mono">{formatDuration(callDuration)}</p>
          </div>

          {/* User's Camera (Picture-in-Picture) */}
          <div className="absolute bottom-4 right-4 h-32 w-32 overflow-hidden rounded-lg border-2 border-primary bg-muted">
            <div className="flex h-full items-center justify-center bg-gradient-to-br from-primary/20 to-accent/20">
              <div className="text-center">
                <p className="text-xs font-semibold text-foreground">You</p>
                <p className="text-lg">👤</p>
              </div>
            </div>
          </div>
        </div>

        {/* Control Bar */}
        <div className="flex items-center justify-center gap-4 rounded-lg bg-card p-4">
          <Button
            onClick={() => setIsMicOn(!isMicOn)}
            className={`h-12 w-12 rounded-full p-0 ${
              isMicOn ? "bg-muted hover:bg-muted/80" : "bg-destructive hover:bg-destructive/80 text-white"
            }`}
            title={isMicOn ? "Mute" : "Unmute"}
          >
            {isMicOn ? "🎤" : "🔇"}
          </Button>

          <Button
            onClick={() => setIsVideoOn(!isVideoOn)}
            className={`h-12 w-12 rounded-full p-0 ${
              isVideoOn ? "bg-muted hover:bg-muted/80" : "bg-destructive hover:bg-destructive/80 text-white"
            }`}
            title={isVideoOn ? "Stop Video" : "Start Video"}
          >
            {isVideoOn ? "📹" : "❌"}
          </Button>

          <Button
            onClick={() => setIsScreenSharing(!isScreenSharing)}
            className={`h-12 w-12 rounded-full p-0 ${
              isScreenSharing ? "bg-primary hover:bg-primary/90 text-primary-foreground" : "bg-muted hover:bg-muted/80"
            }`}
            title={isScreenSharing ? "Stop Sharing" : "Share Screen"}
          >
            {isScreenSharing ? "📺" : "🖥️"}
          </Button>

          <Button
            onClick={() => setShowChat(!showChat)}
            className="h-12 w-12 rounded-full bg-muted p-0 hover:bg-muted/80"
            title="Toggle Chat"
          >
            💬
          </Button>

          <Button
            onClick={() => window.history.back()}
            className="h-12 rounded-full bg-destructive px-6 font-semibold text-white hover:bg-destructive/90"
          >
            End Call
          </Button>
        </div>
      </div>

      {/* Chat Sidebar */}
      {showChat && (
        <div className="w-80 flex flex-col gap-4 rounded-lg bg-card border border-border p-4">
          <h2 className="font-semibold text-foreground">Chat</h2>

          {/* Messages */}
          <div className="flex-1 space-y-4 overflow-y-auto">
            <div className="space-y-2">
              <div className="text-xs text-foreground/60">{doctor.name}</div>
              <div className="rounded-lg bg-muted p-3">
                <p className="text-sm text-foreground">Hello! I can see you clearly. How are you feeling today?</p>
              </div>
            </div>

            <div className="space-y-2 text-right">
              <div className="text-xs text-foreground/60">You</div>
              <div className="rounded-lg bg-primary p-3">
                <p className="text-sm text-primary-foreground">
                  Great, thanks for asking. I have been experiencing some headaches.
                </p>
              </div>
            </div>

            <div className="space-y-2">
              <div className="text-xs text-foreground/60">{doctor.name}</div>
              <div className="rounded-lg bg-muted p-3">
                <p className="text-sm text-foreground">
                  I see. Let me ask you a few questions to better understand your symptoms.
                </p>
              </div>
            </div>
          </div>

          {/* Message Input */}
          <div className="flex gap-2 border-t border-border pt-4">
            <input
              type="text"
              placeholder="Type a message..."
              className="flex-1 rounded-lg border border-border bg-input px-3 py-2 text-sm text-foreground placeholder:text-foreground/40 focus:outline-none focus:ring-2 focus:ring-primary"
            />
            <Button className="bg-primary text-primary-foreground hover:bg-primary/90" size="sm">
              Send
            </Button>
          </div>
        </div>
      )}
    </div>
  )
}
