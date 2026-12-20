#pragma once

#include "trek/host/institutional_abi.h"

// An observation owns its native ticket until poll consumes it. A consumed
// completion stays private until the native current check confirms its facts.
class FHostInstitutionalRead
{
public:
    FHostInstitutionalRead(uint64_t InTicket, uint64_t InCorrelation, uint32_t InOperation)
        : Ticket(InTicket), Correlation(InCorrelation), Operation(InOperation) {}

    uint32_t GetOperation() const { return Operation; }

    template<typename Poll, typename Current, typename Discard>
    bool Advance(Poll PollTicket, Current CheckCurrent, Discard DiscardTicket,
                 TrekHostInstitutionalCompletion& Published)
    {
        if (bTicketOutstanding)
        {
            Completion = {};
            Completion.size = sizeof(Completion);
            const auto Code = PollTicket(Ticket, &Completion);
            if (Code == TREK_HOST_PENDING || Code == TREK_HOST_RETRY) return false;

            if (Code != TREK_HOST_OK) DiscardTicket(Ticket);
            bTicketOutstanding = false;
            if (Code != TREK_HOST_OK || Completion.size != sizeof(Completion) ||
                Completion.ticket != Ticket || Completion.operation != Operation ||
                Completion.correlation != Correlation)
            {
                Reject(Code == TREK_HOST_OK ? TREK_HOST_GENERATION_EXPIRED : Code);
            }
        }

        if (Completion.code == TREK_HOST_OK)
        {
            const auto Code = CheckCurrent(Completion);
            if (Code == TREK_HOST_RETRY) return false;
            if (Code != TREK_HOST_OK) Reject(TREK_HOST_GENERATION_EXPIRED);
        }

        Published = Completion;
        return true;
    }

    template<typename Discard>
    void Abandon(Discard DiscardTicket)
    {
        if (bTicketOutstanding) DiscardTicket(Ticket);
        bTicketOutstanding = false;
        Completion = {};
    }

private:
    void Reject(TrekHostCode Code)
    {
        Completion = {};
        Completion.size = sizeof(Completion);
        Completion.ticket = Ticket;
        Completion.operation = Operation;
        Completion.correlation = Correlation;
        Completion.code = Code;
    }

    uint64_t Ticket, Correlation;
    uint32_t Operation;
    bool bTicketOutstanding = true;
    TrekHostInstitutionalCompletion Completion{};
};
