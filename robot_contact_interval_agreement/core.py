
from collections import defaultdict

def run(data):
    points = defaultdict(lambda: [0,0])
    for channel,key in enumerate(("reference","annotation")):
        intervals = data[key]
        if not isinstance(intervals,list) or len(intervals)>10000:
            raise ValueError("interval list")
        for start,end in intervals:
            if type(start) is not int or type(end) is not int or end<=start:
                raise ValueError("interval")
            points[start][channel] += 1
            points[end][channel] -= 1
    counts = [0,0]
    both = union = reference_only = annotation_only = 0
    previous = None
    for point,deltas in sorted(points.items()):
        if previous is not None:
            width = point-previous
            a,b = (count>0 for count in counts)
            union += width if a or b else 0
            both += width if a and b else 0
            reference_only += width if a and not b else 0
            annotation_only += width if b and not a else 0
        counts[0] += deltas[0]
        counts[1] += deltas[1]
        previous = point
    return dict(intersection=both,union=union,reference_only=reference_only,annotation_only=annotation_only)
