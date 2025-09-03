#import socket module
from socket import *
import ssl

msg = "\r\nI love computer networks!"
endmsg = "\r\n.\r\n"

# Choose a mail server (e.g., MSU mail server) and call it mailserver
mailserver = "mail.egr.msu.edu"
mailport = 25
# Create socket called clientSocket and establish a TCP connection with mailserver
# connection with mailserver
#Fill in start
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((mailserver, mailport))
#Fill in end

# Receive from server
recv = clientSocket.recv(1024).decode()
print(recv)
if recv[:3] != '220':
    print('220 reply not received from server.')

# Send HELO command and print server response
heloCommand = 'HELO egr.msu.edu\r\n'
clientSocket.send(heloCommand.encode())
recv1 = clientSocket.recv(1024).decode()
print(recv1)
if recv1[:3] != '250':
    print('250 reply not received from server.')

# Send MAILFROM command to begin a secure connection
#Fill in start
starttlsCommand = 'STARTTLS\r\n'
clientSocket.send(starttlsCommand.encode())
recv_tls = clientSocket.recv(1024).decode()
print(recv_tls)
if recv_tls[:3] != '220':
    print('220 reply not received from server when STARTTLS was sent.')
    #Fill in end

# Wrap the socket with SSL for a secure connection
secureSocket = ssl.wrap_socket(clientSocket)

# Send HELO again after securing the connection
secureSocket.send(heloCommand.encode())
recv2 = secureSocket.recv(1024).decode()
print(recv2)
if recv2[:3] != '250':
    print('250 reply not received from server after STARTTLS.')

# Send MAIL FROM command and print server response.
mailFrom = 'MAIL FROM: <sharm157@egr.msu.edu>\r\n'
#Fill in start
secureSocket.send(mailFrom.encode())
recv3 = secureSocket.recv(1024).decode()
print(recv3)
if recv3[:3] != '250':
    print('250 reply not received from server.')
    #Fill in end

# Send RCPT TO command and print server response.
rcptTo = 'RCPT TO: <sharm157@egr.msu.edu>\r\n'
#Fill in start
secureSocket.send(rcptTo.encode())
recv4 = secureSocket.recv(1024).decode()
print(recv4)
if recv4[:3] != '250':
    print('250 reply not received from server.')
#Fill in end
# Send DATA command and print server response.
dataCommand = 'DATA\r\n'
secureSocket.send(dataCommand.encode())
recv5 = secureSocket.recv(1024).decode()
print(recv5)
if recv5[:3] != '354':
    print('354 reply not received from server.')

# Send message data.
secureSocket.send(msg.encode())

# End the message with a single period.
#Fill in start
secureSocket.send(endmsg.encode())
recv6 = secureSocket.recv(1024).decode()
print(recv6)
if recv6[:3] != '250':
    print('250 reply not received from server.')
    #Fill in end

# Send QUIT command and get server response.
#Fill in start
quitCommand = 'QUIT\r\n'
secureSocket.send(quitCommand.encode())
#Fill in end
recv7 = secureSocket.recv(1024).decode()
print(recv7)
if recv7[:3] != '221':
    print('221 reply not received from server.')

# Close the socket
secureSocket.close()
 
