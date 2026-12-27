from pylsl import StreamInlet, resolve_byprop
#Resolve the stream on the network
streams= resolve_byprop('source_id', 'myuid34234', timeout=10)
if not streams:
    raise SystemExit('Start producer.py first')
#Create an inlet to recieve data

inlet= StreamInlet(streams[0])

print ("Now receiving data...")

while True:
    sample, timestamp= inlet.pull_sample()
    print(f"Timestamp: {timestamp}, Sample: {sample}")
