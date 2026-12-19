#include "HostInstitutionalRead.h"

#include <cstdlib>
#include <iostream>

namespace
{
void Check(bool Condition, const char* Message)
{
    if (!Condition)
    {
        std::cerr << Message << '\n';
        std::exit(EXIT_FAILURE);
    }
}

struct NativeRead
{
    uint64_t Generation = 4;
    uint64_t Epoch = 7;
    unsigned Polls = 0;
    unsigned Checks = 0;
    unsigned Discards = 0;
    bool Busy = true;
    bool Outstanding = true;
    TrekHostCode PollCode = TREK_HOST_OK;

    bool Advance(FHostInstitutionalRead& Read, TrekHostInstitutionalCompletion& Published)
    {
        return Read.Advance(
            [&](uint64_t Ticket, TrekHostInstitutionalCompletion* Out)
            {
                Check(Ticket == 11 && Outstanding, "Polled a consumed or foreign ticket");
                ++Polls;
                if (PollCode == TREK_HOST_OK)
                {
                    Outstanding = false;
                    Out->code = TREK_HOST_OK;
                    Out->ticket = Ticket;
                    Out->correlation = 12;
                    Out->operation = TREK_HOST_PROMOTION;
                    Out->generation = 4;
                    Out->epoch = 7;
                    Out->event_id = 42;
                }
                return PollCode;
            },
            [&](const TrekHostInstitutionalCompletion& Completion)
            {
                ++Checks;
                if (Busy) return TREK_HOST_RETRY;
                return Completion.generation == Generation && Completion.epoch == Epoch
                    ? TREK_HOST_OK : TREK_HOST_GENERATION_EXPIRED;
            },
            [&](uint64_t Ticket) { Discard(Ticket); }, Published);
    }

    void Discard(uint64_t Ticket)
    {
        Check(Ticket == 11 && Outstanding, "Discarded a consumed or foreign ticket");
        Outstanding = false;
        ++Discards;
    }
};

void RetryUntilCurrent(unsigned Retries)
{
    NativeRead Native;
    FHostInstitutionalRead Read(11, 12, TREK_HOST_PROMOTION);
    TrekHostInstitutionalCompletion Published{};
    for (unsigned Frame = 0; Frame < Retries; ++Frame)
    {
        Check(!Native.Advance(Read, Published) && Published.size == 0 && Published.event_id == 0,
              "RETRY exposed or retired an unconfirmed completion");
        Check(Native.Polls == 1 && Native.Checks == Frame + 1 && !Native.Outstanding && !Native.Discards,
              "Each frame must retry only the native current check");
    }
    Native.Busy = false;
    Check(Native.Advance(Read, Published) && Published.code == TREK_HOST_OK && Published.event_id == 42 &&
          Published.generation == 4 && Published.epoch == 7 && Published.correlation == 12,
          "Confirmed completion lost its facts or identity");
    Check(Native.Polls == 1 && Native.Checks == Retries + 1, "Confirmation must not poll again");
}

void Expiry(bool ChangeGeneration, bool RetryFirst)
{
    NativeRead Native;
    FHostInstitutionalRead Read(11, 12, TREK_HOST_PROMOTION);
    TrekHostInstitutionalCompletion Published{};
    if (RetryFirst)
        Check(!Native.Advance(Read, Published), "Busy check must leave the observation pending");
    if (ChangeGeneration) ++Native.Generation;
    else ++Native.Epoch;
    Native.Busy = false;
    Check(Native.Advance(Read, Published) && Published.code == TREK_HOST_GENERATION_EXPIRED,
          "A native expiry must end the observation");
    Check(Published.size == sizeof(Published) && Published.ticket == 11 && Published.operation == TREK_HOST_PROMOTION &&
          Published.correlation == 12 && !Published.event_id && !Published.generation && !Published.epoch,
          "Expiry exposed facts or lost the request identity");
    Check(Native.Polls == 1 && !Native.Discards && !Native.Outstanding, "Expiry must not revisit the ticket");
}

void WorldDetached(bool PollConsumed)
{
    NativeRead Native;
    Native.PollCode = PollConsumed ? TREK_HOST_OK : TREK_HOST_PENDING;
    FHostInstitutionalRead Read(11, 12, TREK_HOST_PROMOTION);
    TrekHostInstitutionalCompletion Published{};
    Check(!Native.Advance(Read, Published), "World should detach while the observation is still pending");
    Read.Abandon([&](uint64_t Ticket) { Native.Discard(Ticket); });
    Check(!Native.Outstanding && Native.Discards == (PollConsumed ? 0u : 1u) &&
          Native.Checks == (PollConsumed ? 1u : 0u) && !Published.size,
          "Detach must release only unconsumed tickets and publish nothing");
}

void FailedPoll()
{
    NativeRead Native;
    Native.PollCode = TREK_HOST_INTERNAL_ERROR;
    FHostInstitutionalRead Read(11, 12, TREK_HOST_PROMOTION);
    TrekHostInstitutionalCompletion Published{};
    Check(Native.Advance(Read, Published) && Published.code == TREK_HOST_INTERNAL_ERROR &&
          Native.Discards == 1 && !Native.Checks && !Native.Outstanding,
          "A terminal poll error must release its ticket and leave no facts");
}
}

int main()
{
    RetryUntilCurrent(1);
    RetryUntilCurrent(4);
    Expiry(false, true);
    Expiry(true, true);
    Expiry(false, false);
    WorldDetached(true);
    WorldDetached(false);
    FailedPoll();
}
