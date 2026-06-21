import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


def generar_figura(Fs=1000, L=2000, ancho_original=0.2, ancho_comprimido=0.05, zoom_freq=50):
	"""Genera y retorna una figura matplotlib con las tres subtramas.

	Retorna: `matplotlib.figure.Figure` listo para embeber.
	"""
	L = int(L)
	T = 1.0 / Fs
	t = np.arange(-L/2, L/2) * T

	# Señales en el dominio del tiempo
	senal_original = np.where(np.abs(t) <= ancho_original / 2, 1.0, 0.0)
	senal_comprimida = np.where(np.abs(t) <= ancho_comprimido / 2, 1.0, 0.0)

	# FFT y eje de frecuencias
	fft_original = np.fft.fftshift(np.fft.fft(senal_original)) / L
	fft_comprimida = np.fft.fftshift(np.fft.fft(senal_comprimida)) / L
	frecuencias = np.fft.fftshift(np.fft.fftfreq(L, T))

	# Limpieza de fase para evitar ruido numérico
	fase_original = np.angle(fft_original)
	fase_original[np.abs(fft_original) < 0.005] = 0
	fase_comprimida = np.angle(fft_comprimida)
	fase_comprimida[np.abs(fft_comprimida) < 0.005] = 0

	fig = Figure(figsize=(10, 8))
	axs = fig.subplots(3, 1)

	axs[0].plot(t, senal_original, label=f'Pulso Ancho ({ancho_original}s)', color='blue', linewidth=2)
	axs[0].plot(t, senal_comprimida, label=f'Pulso Angosto ({ancho_comprimido}s)', color='red', linestyle='--', linewidth=2)
	axs[0].set_title('Dominio del Tiempo: Señales Elementales (Pulso Rectangular)')
	axs[0].set_xlabel('Tiempo (s)')
	axs[0].set_ylabel('Amplitud')
	axs[0].set_xlim([-0.5, 0.5])
	axs[0].grid(True)
	axs[0].legend()

	axs[1].plot(frecuencias, np.abs(fft_original), label='Espectro Pulso Ancho', color='blue', linewidth=2)
	axs[1].plot(frecuencias, np.abs(fft_comprimida), label='Espectro Pulso Angosto', color='red', linestyle='--', linewidth=2)
	axs[1].set_title('Dominio de la Frecuencia: Espectro de Magnitud (Función Sinc)')
	axs[1].set_xlabel('Frecuencia (Hz)')
	axs[1].set_ylabel('|X(f)|')
	axs[1].set_xlim([-zoom_freq, zoom_freq])
	axs[1].grid(True)
	axs[1].legend()

	axs[2].plot(frecuencias, fase_original, label='Fase Pulso Ancho', color='blue', linewidth=2)
	axs[2].plot(frecuencias, fase_comprimida, label='Fase Pulso Angosto', color='red', linestyle='--', linewidth=2)
	axs[2].set_title('Dominio de la Frecuencia: Espectro de Fase')
	axs[2].set_xlabel('Frecuencia (Hz)')
	axs[2].set_ylabel('Fase (rad)')
	axs[2].set_xlim([-zoom_freq, zoom_freq])
	axs[2].grid(True)
	axs[2].legend()

	fig.tight_layout()
	return fig


def main():
	root = tk.Tk()
	root.title('Señales y FFT — Menu')

	params = {
		'Fs': tk.StringVar(value='1000'),
		'L': tk.StringVar(value='2000'),
		'ancho_original': tk.StringVar(value='0.2'),
		'ancho_comprimido': tk.StringVar(value='0.05'),
		'zoom_freq': tk.StringVar(value='50')
	}

	frm = ttk.Frame(root, padding=10)
	frm.pack(fill=tk.BOTH, expand=True)

	# Entradas
	labels = [
		('Frecuencia muestreo Fs (Hz):', 'Fs'),
		('Número de muestras L:', 'L'),
		('Ancho pulso original (s):', 'ancho_original'),
		('Ancho pulso comprimido (s):', 'ancho_comprimido'),
		('Zoom frecuencia ±Hz:', 'zoom_freq')
	]

	for i, (text, key) in enumerate(labels):
		ttk.Label(frm, text=text).grid(row=i, column=0, sticky=tk.W, pady=4)
		ttk.Entry(frm, textvariable=params[key], width=20).grid(row=i, column=1, pady=4)

	canvas_frame = ttk.Frame(root)
	canvas_frame.pack(fill=tk.BOTH, expand=True)

	current_canvas = {'widget': None}

	def graficar():
		try:
			Fs = float(params['Fs'].get())
			L = int(float(params['L'].get()))
			a1 = float(params['ancho_original'].get())
			a2 = float(params['ancho_comprimido'].get())
			z = float(params['zoom_freq'].get())
		except ValueError:
			messagebox.showerror('Error', 'Parámetros inválidos. Revisa las entradas.')
			return

		fig = generar_figura(Fs=Fs, L=L, ancho_original=a1, ancho_comprimido=a2, zoom_freq=z)

		# Limpiar canvas previo
		if current_canvas['widget'] is not None:
			current_canvas['widget'].get_tk_widget().destroy()

		canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
		canvas.draw()
		widget = canvas.get_tk_widget()
		widget.pack(fill=tk.BOTH, expand=True)
		current_canvas['widget'] = canvas

	btn_frame = ttk.Frame(root, padding=6)
	btn_frame.pack(fill=tk.X)

	ttk.Button(btn_frame, text='Graficar', command=graficar).pack(side=tk.LEFT, padx=4)
	# Controles de simulación
	sim_ctrl = ttk.Frame(btn_frame)
	sim_ctrl.pack(side=tk.LEFT, padx=8)

	speed_label = ttk.Label(sim_ctrl, text='Velocidad:')
	speed_label.pack(side=tk.LEFT, padx=(0,4))
	speed_scale = ttk.Scale(sim_ctrl, from_=0.01, to=1.0, value=0.1, orient=tk.HORIZONTAL)
	speed_scale.pack(side=tk.LEFT)

	ttk.Button(btn_frame, text='Iniciar simulación', command=lambda: start_simulation(params, current_canvas, speed_scale, root)).pack(side=tk.LEFT, padx=4)
	ttk.Button(btn_frame, text='Detener simulación', command=lambda: stop_simulation(current_canvas)).pack(side=tk.LEFT, padx=4)
	ttk.Button(btn_frame, text='Salir', command=root.destroy).pack(side=tk.RIGHT, padx=4)

	root.mainloop()


def build_simulation_figure(Fs, L, ancho_original, ancho_comprimido, zoom_freq):
	# Crea figura inicial y devuelve fig, lines
	L = int(L)
	T = 1.0 / Fs
	t = np.arange(-L/2, L/2) * T

	senal_original = np.where(np.abs(t) <= ancho_original / 2, 1.0, 0.0)
	senal_comprimida = np.where(np.abs(t) <= ancho_comprimido / 2, 1.0, 0.0)

	fft_original = np.fft.fftshift(np.fft.fft(senal_original)) / L
	fft_comprimida = np.fft.fftshift(np.fft.fft(senal_comprimida)) / L
	frecuencias = np.fft.fftshift(np.fft.fftfreq(L, T))

	fase_original = np.angle(fft_original)
	fase_original[np.abs(fft_original) < 0.005] = 0
	fase_comprimida = np.angle(fft_comprimida)
	fase_comprimida[np.abs(fft_comprimida) < 0.005] = 0

	fig = Figure(figsize=(10, 8))
	axs = fig.subplots(3, 1)

	l0, = axs[0].plot(t, senal_original, color='blue', linewidth=2)
	l1, = axs[0].plot(t, senal_comprimida, color='red', linestyle='--', linewidth=2)
	axs[0].set_xlim([-0.5, 0.5])
	axs[0].grid(True)

	l2, = axs[1].plot(frecuencias, np.abs(fft_original), color='blue', linewidth=2)
	l3, = axs[1].plot(frecuencias, np.abs(fft_comprimida), color='red', linestyle='--', linewidth=2)
	axs[1].set_xlim([-zoom_freq, zoom_freq])
	axs[1].grid(True)

	l4, = axs[2].plot(frecuencias, fase_original, color='blue', linewidth=2)
	l5, = axs[2].plot(frecuencias, fase_comprimida, color='red', linestyle='--', linewidth=2)
	axs[2].set_xlim([-zoom_freq, zoom_freq])
	axs[2].grid(True)

	fig.tight_layout()
	lines = (t, frecuencias, (l0, l1, l2, l3, l4, l5))
	return fig, lines


def start_simulation(params, current_canvas, speed_scale, root):
	if current_canvas.get('running'):
		return
	try:
		Fs = float(params['Fs'].get())
		L = int(float(params['L'].get()))
		a1 = float(params['ancho_original'].get())
		a2 = float(params['ancho_comprimido'].get())
		z = float(params['zoom_freq'].get())
	except ValueError:
		messagebox.showerror('Error', 'Parámetros inválidos para iniciar simulación.')
		return

	fig, lines = build_simulation_figure(Fs, L, a1, a2, z)
	t_vals, freq_vals, line_objs = lines

	# Limpiar canvas previo
	if current_canvas.get('widget') is not None:
		current_canvas['widget'].get_tk_widget().destroy()

	canvas = FigureCanvasTkAgg(fig, master=root.children.get('!frame2') or root)
	canvas.draw()
	widget = canvas.get_tk_widget()
	widget.pack(fill=tk.BOTH, expand=True)
	current_canvas['widget'] = canvas
	current_canvas['running'] = True
	current_canvas['t'] = 0.0

	# parámetros de oscilación del ancho
	min_w = min(a1, a2) * 0.2
	max_w = max(a1, a2) * 1.5
	amp = (max_w - min_w) / 2.0
	mid = (max_w + min_w) / 2.0

	def step():
		if not current_canvas.get('running'):
			return
		dt = max(0.01, float(speed_scale.get()))
		current_canvas['t'] += dt
		# ancho variable (oscila con seno)
		ancho_dyn = mid + amp * np.sin(2 * np.pi * 0.5 * current_canvas['t'])

		# recalcular señales
		T = 1.0 / Fs
		t = t_vals
		senal_original = np.where(np.abs(t) <= a1 / 2, 1.0, 0.0)
		senal_dynamic = np.where(np.abs(t) <= ancho_dyn / 2, 1.0, 0.0)

		# FFT
		fft_original = np.fft.fftshift(np.fft.fft(senal_original)) / L
		fft_dynamic = np.fft.fftshift(np.fft.fft(senal_dynamic)) / L
		frecuencias = np.fft.fftshift(np.fft.fftfreq(L, T))

		fase_original = np.angle(fft_original)
		fase_original[np.abs(fft_original) < 0.005] = 0
		fase_dynamic = np.angle(fft_dynamic)
		fase_dynamic[np.abs(fft_dynamic) < 0.005] = 0

		l0, l1, l2, l3, l4, l5 = line_objs
		l0.set_ydata(senal_original)
		l1.set_ydata(senal_dynamic)
		l2.set_ydata(np.abs(fft_original))
		l3.set_ydata(np.abs(fft_dynamic))
		l4.set_ydata(fase_original)
		l5.set_ydata(fase_dynamic)

		canvas.draw()
		root.after(int(1000 * dt), step)

	# Iniciar loop
	root.after(1, step)


def stop_simulation(current_canvas):
	current_canvas['running'] = False


if __name__ == '__main__':
	main()