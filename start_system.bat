@echo off
REM Start the complete system
echo ============================================================
echo Starting Journal Paper Classifier System
echo ============================================================
echo.

echo This will start the Spark Streaming Consumer
echo Make sure Kafka is running before proceeding!
echo.
echo Press Ctrl+C to stop the system
echo.
pause

python spark_streaming_consumer.py
