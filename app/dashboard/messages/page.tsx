"use client"

import { useState } from "react"
import { messages } from "@/lib/mock-data"
import { useAuth } from "@/lib/auth-context"
import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"

export default function MessagesPage() {
  const { user } = useAuth()
  const [selectedConversation, setSelectedConversation] = useState<string | null>(null)

  // Get unique conversations
  const conversations = [
    {
      id: "doctor-1",
      name: "Dr. Michael Chen",
      specialty: "General Practice",
      avatar: "/male-doctor.png",
      lastMessage: messages[messages.length - 1].content,
      unread: 0,
    },
    {
      id: "doctor-2",
      name: "Dr. Emily Rodriguez",
      specialty: "Cardiology",
      avatar: "/female-doctor-cardiology.jpg",
      lastMessage: "Please schedule your follow-up appointment",
      unread: 0,
    },
    {
      id: "doctor-3",
      name: "Dr. James Wilson",
      specialty: "Dermatology",
      avatar: "/male-dermatologist.jpg",
      lastMessage: "The prescription has been sent to your pharmacy",
      unread: 1,
    },
  ]

  const selectedConvo = conversations.find((c) => c.id === selectedConversation)
  const conversationMessages = messages.filter(
    (msg) => (msg.senderId === selectedConversation || msg.receiverId === user?.id) && selectedConversation,
  )

  return (
    <div className="flex h-full gap-4 p-8">
      {/* Conversations List */}
      <div className="w-80 flex flex-col gap-4">
        <div>
          <h1 className="text-3xl font-bold text-foreground">Messages</h1>
          <p className="mt-2 text-foreground/60">Chat with your doctors</p>
        </div>

        <div className="flex-1 space-y-2 overflow-y-auto">
          {conversations.length > 0 ? (
            conversations.map((conversation) => (
              <button
                key={conversation.id}
                onClick={() => setSelectedConversation(conversation.id)}
                className={`w-full rounded-lg border-2 p-3 text-left transition-all ${
                  selectedConversation === conversation.id
                    ? "border-primary bg-primary/5"
                    : "border-border hover:border-primary/50"
                }`}
              >
                <div className="flex items-center gap-3">
                  <Avatar className="h-12 w-12 flex-shrink-0">
                    <AvatarImage src={conversation.avatar || "/placeholder.svg"} alt={conversation.name} />
                    <AvatarFallback className="bg-primary text-primary-foreground">
                      {conversation.name.charAt(0)}
                    </AvatarFallback>
                  </Avatar>
                  <div className="flex-1 overflow-hidden">
                    <div className="flex items-center justify-between gap-2">
                      <h3 className="font-semibold text-foreground">{conversation.name}</h3>
                      {conversation.unread > 0 && (
                        <span className="inline-flex h-5 w-5 items-center justify-center rounded-full bg-primary text-xs font-bold text-primary-foreground">
                          {conversation.unread}
                        </span>
                      )}
                    </div>
                    <p className="truncate text-xs text-accent">{conversation.specialty}</p>
                    <p className="truncate text-xs text-foreground/60">{conversation.lastMessage}</p>
                  </div>
                </div>
              </button>
            ))
          ) : (
            <Card className="border-border">
              <CardContent className="py-8 text-center">
                <p className="text-foreground/60">No conversations yet</p>
              </CardContent>
            </Card>
          )}
        </div>
      </div>

      {/* Chat Area */}
      {selectedConvo ? (
        <div className="flex flex-1 flex-col gap-4 rounded-lg border border-border bg-card">
          {/* Chat Header */}
          <div className="border-b border-border p-4">
            <div className="flex items-center gap-3">
              <Avatar className="h-10 w-10">
                <AvatarImage src={selectedConvo.avatar || "/placeholder.svg"} alt={selectedConvo.name} />
                <AvatarFallback className="bg-primary text-primary-foreground">
                  {selectedConvo.name.charAt(0)}
                </AvatarFallback>
              </Avatar>
              <div>
                <h2 className="font-semibold text-foreground">{selectedConvo.name}</h2>
                <p className="text-xs text-foreground/60">{selectedConvo.specialty}</p>
              </div>
            </div>
          </div>

          {/* Messages */}
          <div className="flex-1 space-y-4 overflow-y-auto p-4">
            {conversationMessages.length > 0 ? (
              conversationMessages.map((msg) => (
                <div key={msg.id} className={`flex ${msg.senderId === user?.id ? "justify-end" : "justify-start"}`}>
                  <div
                    className={`max-w-xs rounded-lg px-4 py-2 ${
                      msg.senderId === user?.id ? "bg-primary text-primary-foreground" : "bg-muted text-foreground"
                    }`}
                  >
                    <p className="text-sm">{msg.content}</p>
                    <p className="mt-1 text-xs opacity-70">
                      {new Date(msg.timestamp).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
                    </p>
                  </div>
                </div>
              ))
            ) : (
              <div className="flex h-full items-center justify-center">
                <p className="text-foreground/60">Start a conversation with {selectedConvo.name}</p>
              </div>
            )}
          </div>

          {/* Message Input */}
          <div className="border-t border-border p-4">
            <div className="flex gap-2">
              <input
                type="text"
                placeholder="Type your message..."
                className="flex-1 rounded-lg border border-border bg-input px-4 py-2 text-foreground placeholder:text-foreground/40 focus:outline-none focus:ring-2 focus:ring-primary"
              />
              <Button className="bg-primary text-primary-foreground hover:bg-primary/90">Send</Button>
            </div>
          </div>
        </div>
      ) : (
        <div className="flex flex-1 items-center justify-center rounded-lg border border-border bg-card">
          <div className="text-center">
            <p className="text-lg text-foreground/60">Select a conversation to start messaging</p>
          </div>
        </div>
      )}
    </div>
  )
}
