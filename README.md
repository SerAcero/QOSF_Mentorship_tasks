Hi

Once again, thank you for your interest in the QC Mentorship program!

We decided to select participants based on how they will manage to do some simple “screening tasks”.

These tasks have been designed to:
- find out if you have the skills necessary to succeed in our program.
- be doable with basic QC knowledge - nothing should be too hard for you to quickly learn.
- allow you to learn some interesting concepts of QC.
- give you some choices depending on your interests.

What we mean by skills is not knowledge and expertise in QC. It’s the ability to code, learn new concepts and to meet deadlines.

What are we looking for in these applications?
Coding skills – clear, readable, well-structured code
Communication – well-described results, easy to understand, tidy.
Reliability – submitted on time, all the points from the task description are met
Research skills – asking good questions and answering them methodically

Also, feel free to be creative – once you finish the basic version of the task, you can expand it.

Choose tasks based on your interests, don’t try to pick the easiest one. 

You need to do only 1 task. Feel free to do all of them, it might be a good learning opportunity, but it won’t affect admissions to the program :)

So here are the tasks:


Task 1 Gate Tomography

When designing a set of universal gates, one must prove that any unitary operation can be performed by combining gates of that set, which is known as circuit equivalence. In this case, you have to find the parameters of the U3 gates:



such that the following circuit is equivalent to a Toffoli gate, in which the U3 gates are marked with ‘?’:


NOTE: The parameters of the U3 gates might not be the same for both!

Task 2  Complex Amplitudes

Your goal is to implement a routine that prepares a two-qubit quantum state given a set of complex amplitudes. The solution should be written from scratch, without relying on high-level quantum libraries (e.g., Qiskit’s initialize, PennyLane’s state preparation templates, etc.). Instead, focus on constructing the state manually using fundamental concepts such as normalization, tensor products, and matrix–vector representations of quantum states and gates.
Requirements

Input: A list or array of four complex amplitudes [a0, a1, a2, a3] that define the desired two-qubit state.
   - Ensure that the state is normalized:
     |a0|^2 + |a1|^2 + |a2|^2 + |a3|^2 = 1

   - If the input is not normalized, include a normalization step.
A representation of the two-qubit quantum state vector, for example as a NumPy array:
     |ψ⟩ = a0|00⟩ + a1|01⟩ + a2|10⟩ + a3|11⟩
 
 - Do not use quantum-specific state preparation functions from libraries.
4. Testing:
   - Write unit tests that check:
     - Normalization is enforced.
     - The output vector has the correct dimension (4 for two qubits).

Stretch Goal
Generalize the implementation to support a three-qubit state given 8 amplitudes.




Task 3 Error Correction 

Error Correction is essential to achieve any quantum advantage in the near future. A basic understanding of the inner workings of the basic error correction tools is essential for any quantum computing scientist. In this task, you will go through these basic tools. 

Build a function to create a simple noise model. Introduce a random Pauli (X with “a” probability,Z with “b” probability) into any circuit. Test the noise model with simple circuits. 
(
Example of the function: 

noise_model(a,b, circuit):
``Given a circuit, it adds a pauli X with “a” probability and pauli Z with “b”           probability  ``
	Return circuit_with_noise

Code the quantum repetition code: https://errorcorrectionzoo.org/c/quantum_repetition. Test the code with the noise model and only X errors. Why does the method not work for Z errors? 
Code the Shor code: https://errorcorrectionzoo.org/c/shor_nine. Test the code with your noise model.
Code the Hamming code: https://errorcorrectionzoo.org/c/hamming743. Test your code with your noise model. 
What are the differences between the Shor and Hamming codes? 
What challenges have you detected in the process of building the error-correcting codes? 


