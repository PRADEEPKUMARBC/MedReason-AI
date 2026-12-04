"use client";

import { useState, type FormEvent } from "react";
import { Bot, Send, ShieldCheck, Trash2, User } from "lucide-react";
import type { AgentChatResponse } from "@/types/api";

type Message = {
  id: number;
  role: "user" | "assistant";
  text: string;
  timestamp: string;
  response?: AgentChatResponse;
};

const suggestions = [
  "Explain common cold symptoms.",
  "What is blood pressure?",
  "What does a CBC test measure?",
  "What is paracetamol generally used for?",
];

export default function AssistantPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function sendMessage(event?: FormEvent, suggested?: string) {
    event?.preventDefault();
    const text = (suggested ?? input).trim();
    if (!text || sending) return;

    setError(null);
    setSending(true);
    setMessages((current) => [
      ...current,
      {
        id: Date.now(),
        role: "user",
        text,
        timestamp: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
      },
    ]);
    setInput("");

    try {
      const response = await fetch("/api/healthcare-agent/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, language: "en" }),
      });
      const body = await response.json();
      if (!response.ok) {
        throw new Error(body.message || "The healthcare agent could not complete the request.");
      }
      setMessages((current) => [
        ...current,
        {
          id: Date.now() + 1,
          role: "assistant",
          text: body.answer,
          timestamp: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
          response: body as AgentChatResponse,
        },
      ]);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "The healthcare agent is unavailable.");
    } finally {
      setSending(false);
    }
  }

  return (
    <div className="grid min-h-[calc(100vh-10rem)] gap-5 xl:grid-cols-[minmax(0,1fr)_280px]">
      <section className="flex min-h-[620px] flex-col overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm">
        <header className="flex items-center justify-between border-b border-slate-200 px-5 py-4">
          <div className="flex items-center gap-3">
            <span className="grid h-10 w-10 place-items-center rounded-xl bg-teal-700 text-white">
              <Bot className="h-5 w-5" />
            </span>
            <div>
              <h1 className="font-semibold text-slate-950">AI Healthcare Assistant</h1>
              <p className="text-xs text-slate-500">Retrieval-based educational information</p>
            </div>
          </div>
          <button
            type="button"
            onClick={() => { setMessages([]); setError(null); }}
            className="inline-flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2 text-sm text-slate-600 hover:bg-slate-50"
          >
            <Trash2 className="h-4 w-4" /> Clear
          </button>
        </header>

        <div className="flex-1 space-y-5 overflow-y-auto bg-slate-50/70 p-4 sm:p-6" aria-live="polite">
          {messages.length === 0 && (
            <div className="mx-auto max-w-xl py-12 text-center">
              <span className="mx-auto grid h-14 w-14 place-items-center rounded-2xl bg-teal-50 text-teal-700">
                <ShieldCheck className="h-7 w-7" />
              </span>
              <h2 className="mt-4 text-xl font-semibold">Ask about general healthcare</h2>
              <p className="mt-2 text-sm leading-6 text-slate-600">
                Responses use a verified local knowledge index and are not a substitute for professional care.
              </p>
              <div className="mt-5 flex flex-wrap justify-center gap-2">
                {suggestions.map((suggestion) => (
                  <button
                    key={suggestion}
                    type="button"
                    onClick={() => sendMessage(undefined, suggestion)}
                    className="rounded-full border border-slate-200 bg-white px-3 py-2 text-xs text-slate-700 hover:border-teal-500"
                  >
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          )}
          {messages.map((message) => (
            <div key={message.id} className={`flex gap-3 ${message.role === "user" ? "justify-end" : "justify-start"}`}>
              {message.role === "assistant" && (
                <span className="grid h-8 w-8 shrink-0 place-items-center rounded-lg bg-teal-700 text-white">
                  <Bot className="h-4 w-4" />
                </span>
              )}
              <div className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm leading-6 sm:max-w-[72%] ${
                message.role === "user"
                  ? "rounded-br-md bg-[#0f2747] text-white"
                  : "rounded-bl-md border border-slate-200 bg-white text-slate-700"
              }`}>
                <p className="whitespace-pre-wrap">{message.text}</p>
                {message.response?.emergency_flag && (
                  <p className="mt-3 rounded-lg border border-red-200 bg-red-50 p-3 font-semibold text-red-800">
                    Emergency guidance is shown. Seek immediate help.
                  </p>
                )}
                {message.response?.sources && message.response.sources.length > 0 && (
                  <div className="mt-3 border-t border-slate-200 pt-3">
                    <p className="text-xs font-semibold text-slate-500">Sources</p>
                    <ul className="mt-1 space-y-1">
                      {message.response.sources.map((source) => (
                        <li key={source.url}>
                          <a href={source.url} target="_blank" rel="noreferrer" className="text-teal-700 underline">
                            {source.publisher}: {source.title}
                          </a>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
                <p className="mt-2 text-[11px] opacity-60">{message.timestamp}</p>
              </div>
              {message.role === "user" && (
                <span className="grid h-8 w-8 shrink-0 place-items-center rounded-lg bg-slate-200 text-slate-700">
                  <User className="h-4 w-4" />
                </span>
              )}
            </div>
          ))}
          {sending && (
            <div className="flex items-center gap-3 text-sm text-slate-500">
              <span className="grid h-8 w-8 place-items-center rounded-lg bg-teal-700 text-white"><Bot className="h-4 w-4" /></span>
              Retrieving a verified local response...
            </div>
          )}
        </div>

        {error && (
          <div role="alert" className="mx-5 mb-3 rounded-xl border border-red-200 bg-red-50 p-3 text-sm text-red-800">
            {error}
          </div>
        )}

        <form onSubmit={sendMessage} className="border-t border-slate-200 p-4">
          <div className="flex items-end gap-3">
            <textarea
              value={input}
              onChange={(event) => setInput(event.target.value)}
              maxLength={2000}
              rows={2}
              placeholder="Ask about healthcare education or medicine information..."
              className="min-h-14 flex-1 resize-none rounded-xl border border-slate-300 px-4 py-3 text-sm outline-none focus:border-teal-600"
            />
            <button
              type="submit"
              disabled={!input.trim() || sending}
              className="grid h-12 w-12 place-items-center rounded-xl bg-teal-700 text-white disabled:opacity-50"
              aria-label="Send message"
            >
              <Send className="h-5 w-5" />
            </button>
          </div>
        </form>
      </section>

      <aside className="space-y-4">
        <section className="rounded-2xl border border-slate-200 bg-white p-5">
          <h2 className="font-semibold">Safety notice</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">
            This is an educational research prototype. It does not diagnose, prescribe, or replace professional care.
          </p>
        </section>
        <section className="rounded-2xl border border-amber-200 bg-amber-50 p-5">
          <h2 className="font-semibold text-amber-950">Possible emergency</h2>
          <p className="mt-2 text-sm leading-6 text-amber-900">
            Severe symptoms or a rapidly worsening condition require immediate local medical help.
          </p>
        </section>
      </aside>
    </div>
  );
}
