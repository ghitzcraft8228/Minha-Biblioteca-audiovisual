"""Transcrição vocal local. Trabalha com cópias temporárias em mono."""
import argparse, os, subprocess, sys, json, tempfile
from pathlib import Path
import pretty_midi, soundfile as sf
from music21 import converter

def transcrever(entrada, destino):
    root=Path(os.environ.get('ROSVOT_HOME','~/.local/share/rosvot-0.1.0')).expanduser().resolve()
    repo=root/'ROSVOT-3c8332bf43adae35f6e4d64971862f2f6139b310'
    if not (repo/'checkpoints/rosvot/model.pt').exists():
        raise RuntimeError('Execute bash instalar.sh primeiro.')
    destino=destino.resolve()
    if destino.exists(): raise FileExistsError('Escolha uma pasta de saída nova.')
    env=dict(os.environ, PYTHONPATH=str(repo), CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='3', TORCH_FORCE_WEIGHTS_ONLY_LOAD='1')
    saida=pretty_midi.PrettyMIDI(resolution=960)
    voz=pretty_midi.Instrument(program=53,name='Melodia experimental')
    saida.instruments.append(voz)
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(entrada.resolve()),'-vn','-ar','24000','-ac','1',str(base/'audio.wav')],check=True)
        with sf.SoundFile(base/'audio.wav') as audio:
            duracao=len(audio)/24000
            for inicio in range(0,len(audio),60*24000):
                fim=min(inicio+60*24000,len(audio))
                offset=max(0,inicio-2*24000)
                audio.seek(offset)
                y=audio.read(fim-offset+2*24000)
                if abs(y).max()<1e-5: continue
                trecho=base/str(inicio)
                trecho.mkdir()
                sf.write(trecho/'parte.wav',y,24000)
                subprocess.run([sys.executable,'inference/rosvot.py','-o',str(trecho/'resultado'),'-p',str(trecho/'parte.wav')],env=env,cwd=repo,check=True)
                mid=pretty_midi.PrettyMIDI(str(trecho/'resultado/midi/output.mid'))
                for inst in mid.instruments:
                    for n in inst.notes:
                        n.start+=offset/24000
                        n.end=min(duracao,n.end+offset/24000)
                        if inicio/24000<=n.start<fim/24000 and n.end>n.start:
                            voz.notes.append(n)
    if not voz.notes: raise ValueError('Nenhuma nota detectada.')
    voz.notes.sort(key=lambda n:n.start)
    destino.mkdir(parents=True)
    saida.write(str(destino/'voz.mid'))
    eventos=[dict(midi=n.pitch,start=n.start,duration=n.end-n.start) for n in voz.notes]
    (destino/'notas.json').write_text(json.dumps({'notes':eventos},indent=2))
    converter.parse(str(destino/'voz.mid')).write('musicxml',fp=str(destino/'voz.musicxml'))
    return eventos

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('entrada',type=Path)
    p.add_argument('destino',type=Path)
    print(len(transcrever(**vars(p.parse_args()))),'notas provisórias')
