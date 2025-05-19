FROM python:3.13

RUN apt-get update
RUN apt-get install libmagic1 -y

RUN pip3 install --upgrade pip
RUN pip3 install python-magic

WORKDIR /home/polyglotl
COPY ./src/. /home/polyglotl/

ENTRYPOINT ["python", "-u", "/home/polyglotl/main.py"]
