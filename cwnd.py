
def simulate(filename):
    with open(filename, "r") as file:
        events = file.readlines()

    ssthresh = int(events[0].split()[1])
    cwnd = 1

    print(f"{'Round':<8}{'cwnd':<8}{'ssthresh':<12}{'Event'}")

    round_num = 0

    for line in events[1:]:
        event = line.strip()

        if not event:
            continue

        round_num += 1
        start_cwnd = cwnd
        current_ssthresh = ssthresh

        print(f"{round_num:<8}{start_cwnd:<8}{current_ssthresh:<12}{event}")

        if event == "ack":
            if cwnd < ssthresh:
                cwnd = min(2 * cwnd, ssthresh)
            else:
                cwnd += 1

        elif event == "triple":
            ssthresh = cwnd // 2
            cwnd = ssthresh

        elif event == "timeout":
            ssthresh = cwnd // 2
            cwnd = 1


if __name__ == "__main__":
    import sys
    simulate(sys.argv[1])
