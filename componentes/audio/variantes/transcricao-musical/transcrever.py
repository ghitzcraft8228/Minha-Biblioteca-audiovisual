"""Transcrição experimental. Use material próprio ou autorizado."""
import os, sys, subprocess, json, argparse
from pathlib import Path
for k in ['OMP_NUM_THREADS','TF_NUM_INTRAOP_THREADS','TF_NUM_INTEROP_THREADS']:
    os.environ.setdefault(k,'2')
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL','3')

def processar(entrada, pasta, separar=False, altura=False):
    pasta.mkdir(parents=True, exist_ok=False)
    wav=pasta/'entrada.wav'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(entrada.resolve()),'-vn','-ar','44100','-ac','2',str(wav)],check=True)
    if separar:
        subprocess.run([sys.executable,'-m','demucs','-n','htdemucs','--two-stems','vocals','-d','cpu','--shifts','0','-o',str(pasta),str(wav)],check=True)
        wav=pasta/'htdemucs/entrada/vocals.wav'
    import basic_pitch
    from basic_pitch.inference import predict
    model=Path(basic_pitch.__file__).parent/'saved_models/icassp_2022/nmp.onnx'
    _, midi, _=predict(str(wav),model_or_model_path=str(model))
    notes=sorted([dict(midi=int(n.pitch),start=float(n.start),duration=float(n.end-n.start)) for inst in midi.instruments for n in inst.notes if n.end>n.start],key=lambda n:n['start'])
    if not notes:
        raise ValueError('Nenhuma nota detectada. Revise a fonte ou teste sem separação.')
    midi.write(str(pasta/'rascunho.mid'))
    (pasta/'notas.json').write_text(json.dumps({'notes':notes},indent=2))
    from music21 import converter
    converter.parse(str(pasta/'rascunho.mid')).write('musicxml',fp=str(pasta/'rascunho.musicxml'))
    if altura:
        import librosa, torch, torchcrepe, numpy as np
        y,sr=librosa.load(str(wav),sr=16000)
        hz,conf=torchcrepe.predict(torch.from_numpy(y)[None,:],sr,160,50,1500,model='tiny',batch_size=128,return_periodicity=True)
        np.savetxt(pasta/'altura.csv',np.c_[np.arange(hz.shape[1])/100,hz[0].numpy(),conf[0].numpy()],delimiter=',',header='segundos,hz,periodicidade',comments='')
    return notes

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('entrada',type=Path)
    p.add_argument('pasta',type=Path,help='Nova pasta para os resultados')
    p.add_argument('--separar',action='store_true')
    p.add_argument('--altura',action='store_true')
    print(len(processar(**vars(p.parse_args()))),'notas provisórias')
