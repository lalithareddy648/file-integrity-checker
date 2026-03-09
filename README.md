# file-integrity-checker
# FILE INTEGRITY CHECKER

**COMPANY**: CODTECH IT SOLUTIONS

**NAME**: REDDY LALITHA SAI AKSHAYA

**INTERN ID**: CTIS5857

**DOMAIN**: CYBER SECURITY AND ETHICAL HACKING

**DURATION**: 4 WEEKS

**MENTOR**: NEELA SANTOSH

---

## TASK DESCRIPTION

The objective of this task is to develop a File Integrity Checker using Python that can monitor files in a specified directory and detect any changes made to those files. File integrity monitoring is an important concept in cybersecurity because it ensures that files have not been altered by unauthorized users or malicious software. Maintaining file integrity is essential for protecting sensitive data and maintaining the security of computer systems.

In many organizations and computer systems, attackers attempt to modify important files such as configuration files, system files, or sensitive documents. These changes may be used to introduce malware, steal information, or disrupt system operations. A file integrity monitoring system helps detect such unauthorized changes and alerts administrators so that they can take appropriate actions.

In this project, Python programming language is used to implement a simple file monitoring system. Python is widely used in cybersecurity because of its simplicity, flexibility, and powerful built-in libraries. The program uses cryptographic hashing techniques to generate unique hash values for files. A hash value is a fixed-length string generated from the content of a file. Even a small modification in the file content will produce a completely different hash value. This makes hashing a reliable method for detecting file changes.

The program begins by asking the user to enter the path of the folder that needs to be monitored. Once the folder path is entered, the program scans all the files present in that directory. It then calculates the SHA-256 hash value of each file using Python’s hashlib library. These hash values are stored as the original reference values for later comparison.

After calculating the initial hash values, the program enters monitoring mode. In this mode, the program waits for the user to press the Enter key to check for any changes in the files. When the user presses Enter, the program scans the folder again and recalculates the hash values of all files currently present in the directory.

The newly generated hash values are then compared with the original hash values stored earlier. If the hash values are the same, it means the file has not been modified. If the hash values are different, the program identifies that the file has been modified and displays a message indicating that the file has been changed.

In addition to detecting modified files, the program can also detect deleted files and newly added files. If a file that was originally present is no longer found in the directory, the program reports that the file has been deleted. Similarly, if a new file appears in the directory that was not part of the original scan, the program detects it and informs the user that a new file has been added.

This project demonstrates the practical use of hashing algorithms in cybersecurity applications. File integrity monitoring tools are widely used in organizations to protect sensitive information and maintain system security. Popular security tools such as Tripwire and OSSEC use similar techniques to monitor file changes and detect potential security threats.

The project also helps in understanding several important Python concepts such as file handling, directory management, and the use of built-in libraries. The OS module is used to access directories and files, while the hashlib module is used to generate secure hash values.

One of the main advantages of this project is its simplicity and ease of implementation. The program does not require any external libraries and can run on any system where Python is installed. It is lightweight and consumes minimal system resources while performing file monitoring operations.

Although this project is a basic implementation of file integrity monitoring, it provides a strong foundation for building more advanced security tools. Future improvements can include automatic real-time monitoring, logging detected changes into a file, sending alerts or notifications when changes are detected, and creating a graphical user interface to make the tool more user-friendly.

Overall, this project demonstrates how cybersecurity concepts can be applied using Python programming. It highlights the importance of monitoring files and maintaining data integrity in computer systems. By implementing this File Integrity Checker, we gain practical experience in using hashing algorithms and developing simple security tools that help detect unauthorized file modifications.
#OUTPUT

<img width="1366" height="768" alt="Image" src="https://github.com/user-attachments/assets/b41638fd-b0a4-44d7-ab89-ea6e18ec657c" />
