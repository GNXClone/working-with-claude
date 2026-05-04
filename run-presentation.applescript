-- Working With Claude — Keynote auto-narrator
-- Plays slide-NN.mp3, then waits [PAUSE]s, then advances Keynote.
-- Last slide does not advance (END marker).
--
-- Usage from terminal:
--   osascript /Users/mpitts/Desktop/PresentationFiles/run-presentation.applescript
--
-- Press Esc in Keynote to exit early.

property audioDir : "/Users/mpitts/Desktop/PresentationFiles/working-with-claude-audio/"

-- Per-slide pause-after-audio in seconds (index = slide number).
property pauseSeconds : {1.0, 1.0, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 2.0, 2.0}
property totalSlides : 13

on twoDigit(n)
	if n < 10 then
		return "0" & n
	else
		return n as string
	end if
end twoDigit

on playSlide(slideNum)
	set padded to my twoDigit(slideNum)
	set audioPath to audioDir & "slide-" & padded & ".mp3"
	do shell script "/usr/bin/afplay " & quoted form of audioPath
end playSlide

on advanceKeynote()
	tell application "Keynote"
		tell front document to show next
	end tell
end advanceKeynote

on run
	tell application "Keynote"
		activate
		if (count of documents) is 0 then error "No Keynote document open."
		tell front document to start from first slide
	end tell
	delay 1.5

	repeat with i from 1 to totalSlides
		my playSlide(i)
		delay (item i of pauseSeconds)
		if i < totalSlides then my advanceKeynote()
	end repeat
end run
