@echo off
REM Setup script for Kafka on Windows
REM This script helps set up and start Kafka

echo ============================================================
echo Kafka Setup Helper for Journal Paper Classifier
echo ============================================================
echo.

REM Check if KAFKA_HOME is set
if "%KAFKA_HOME%"=="" (
    echo ERROR: KAFKA_HOME environment variable is not set
    echo Please set KAFKA_HOME to your Kafka installation directory
    echo Example: set KAFKA_HOME=C:\kafka
    echo.
    pause
    exit /b 1
)

echo Kafka Home: %KAFKA_HOME%
echo.

echo Select an option:
echo 1. Create Kafka Topic
echo 2. List Kafka Topics
echo 3. Delete Kafka Topic
echo 4. Describe Topic
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto create_topic
if "%choice%"=="2" goto list_topics
if "%choice%"=="3" goto delete_topic
if "%choice%"=="4" goto describe_topic
if "%choice%"=="5" goto end

:create_topic
echo.
echo Creating topic 'journal-papers'...
%KAFKA_HOME%\bin\windows\kafka-topics.bat --create --topic journal-papers --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1
echo.
echo Topic created successfully!
pause
goto end

:list_topics
echo.
echo Listing all topics...
%KAFKA_HOME%\bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092
echo.
pause
goto end

:delete_topic
echo.
echo WARNING: This will delete the 'journal-papers' topic!
set /p confirm="Are you sure? (yes/no): "
if /i "%confirm%"=="yes" (
    %KAFKA_HOME%\bin\windows\kafka-topics.bat --delete --topic journal-papers --bootstrap-server localhost:9092
    echo Topic deleted!
) else (
    echo Cancelled.
)
pause
goto end

:describe_topic
echo.
echo Describing 'journal-papers' topic...
%KAFKA_HOME%\bin\windows\kafka-topics.bat --describe --topic journal-papers --bootstrap-server localhost:9092
echo.
pause
goto end

:end
echo.
echo Done!
