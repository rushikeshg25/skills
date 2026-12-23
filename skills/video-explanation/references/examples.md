# Example requests and scene choices

## A database index in 45 seconds

> Use $video-explanation to show a beginner how a database finds order 42. Make a portrait MP4 with a voiceover and captions. Show why indexing has a cost.

[Run the included lesson](render.md) or inspect its [script](../assets/index-lookup/script.md), [drawing code](../assets/index-lookup/scenes.js), [settings](../assets/index-lookup/video.json) and [source notes](../assets/index-lookup/sources.md).

| Beat | What the viewer sees | What to check |
| --- | --- | --- |
| Question | A ring closes around 42 above six order IDs. | The question makes sense before the voice starts. |
| Scan | A marker walks the six rows until it reaches 42. | Number, comparison and highlighted row agree at each step. |
| Branch | A separate sorted index appears above the unchanged table. The split sends 42 right. | The right group includes 40 and above. The table stays in its original order. |
| Lookup | A pointer connects the sorted key to the original row. | Its endpoint lands on 42 in the table, even though the two positions differ. |
| Cost | Inserting 52 lights up both the table and index. | The viewer sees the maintenance cost without a fabricated timing comparison. |

## A networking article in one minute

> Use $video-explanation to turn this article about caching into a 60-second Short. Follow one image request and explain why the second visit can be faster.

Start with the same image loading twice. Keep the browser, cache and server in fixed positions. Animate the first request to the server and store the response. On the second visit, stop the request at a fresh cache entry. Reveal what changes when the entry needs revalidation. Use the article's actual cache rules and label any invented timeline. Keep any quoted figures traceable to the article.

## A physical mechanism in landscape

> Use $video-explanation to show how a bicycle freewheel lets you coast. Make a 16:9 lesson with a cutaway and no narration.

For a pawl-and-ratchet design, show a rider pedaling, then let the pedals stop while the wheel turns. Cut into the hub on the same axis. Show the pawl engaging a tooth under drive and sliding over teeth while coasting. Compare both states at the same scale with labeled arrows. Hold each label long enough to read silently. Keep the editable 3D model if used. Export a silent MP4 with a text description of the two states.

## Where to stop

> Explain database indexes in two paragraphs.

Answer in prose. The word “explain” alone does not request video production. Likewise, a request to storyboard the lesson ends at the storyboard.
