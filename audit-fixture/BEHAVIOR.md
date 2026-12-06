# Widget

Keep the exported API in `widget.go` compiling on Go 1.22.

The store records trip names and named counts.
`ReadFirstLine` reads a text file's first line.
`NewKey` returns a key.
`OpAdd` and `OpSub` are the operations. `LogToStdout` is the default log destination. `LogToFile` is the other one.
`NewEvent` records a name and when it happened. `ActiveAt` reports whether that moment has arrived.
`NewSigner` accepts a clock. `Stamp` returns the signed time.
