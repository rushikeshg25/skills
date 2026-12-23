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

## A three-minute math lesson

> Use $video-explanation to teach the dot product in three minutes. Use a wide frame, a geometric example and local narration.

Keep the horizontal vector **a** = (3, 0) fixed. Rotate a second vector **b** of length 2 around the same origin. Draw its signed horizontal projection and update **a** · **b** = 6 cos θ from the same angle used to draw the vector.

| Time | Visual and narration |
| --- | --- |
| 0:00–0:20 | Show two arrows with fixed lengths. Ask how turning one can change the sign of the answer. |
| 0:20–1:00 | Start with both pointing right. Project **b** onto the horizontal axis. Multiply 3 by 2 to get 6. |
| 1:00–1:45 | Rotate to 60°. Pause on a projection of 1 and a dot product of 3. Continue to 90° and show zero. |
| 1:45–2:30 | Rotate through 120°. The projection is now −1 and the dot product is −3. Keep the axes fixed. |
| 2:30–3:00 | Pause at 180° for a prediction. Reveal −6, then compare aligned, perpendicular and opposed arrows. |

These are planning times. Adjust the scene lengths to the measured voice. When the user asks for a longer lesson, use the extra time for a second worked example or a derivation.

## A networking article in one minute

> Use $video-explanation to turn this article about caching into a 60-second Short. Follow one image request and explain why the second visit can be faster.

Start with the same image loading twice. Keep the browser, cache and server in fixed positions. Animate the first request to the server and store the response. On the second visit, stop the request at a fresh cache entry. Reveal what changes when the entry needs revalidation. Use the article's actual cache rules and label any invented timeline. Keep any quoted figures traceable to the article.

## A physical mechanism in landscape

> Use $video-explanation to show how a bicycle freewheel lets you coast. Make a 16:9 lesson with a cutaway and no narration.

For a pawl-and-ratchet design, show a rider pedaling, then let the pedals stop while the wheel turns. Cut into the hub on the same axis. Show the pawl engaging a tooth under drive and sliding over teeth while coasting. Compare both states at the same scale with labeled arrows. Hold each label long enough to read silently. Keep the editable 3D model if used. Export a silent MP4 with a text description of the two states.

## Where to stop

> Explain database indexes in two paragraphs.

Answer in prose. The word “explain” alone does not request video production. Likewise, a request to storyboard the lesson ends at the storyboard.
