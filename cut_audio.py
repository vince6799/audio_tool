

from pydub import AudioSegment
import audioop
import argparse

unit=1000
def cut_mp3(filepath,start,end,out_file):
    music = AudioSegment.from_mp3(file=filepath)
    sound_time = music.duration_seconds
    print(f"audio duration time: {sound_time}")
    if not end or end>sound_time:
        cut_end = sound_time* unit
    else:
        cut_end = end * unit
    if not start or start<0:
        cut_start=0
    else:
        cut_start = start * unit
    if cut_start>=cut_end:
        print("start time must less than end time")
        return
    if cut_start>=sound_time*unit:
        print("start time exceed music duration time")
        return
    if not out_file or out_file.strip()=='':
        split_index = filepath.rfind('.')
        if split_index<0:
            print("invalid file name")
            return
        out_file =filepath[:split_index]+'_cut'+filepath[split_index:]
    print(f"cut from {cut_start} to {cut_end}, total {cut_end-cut_start} ms")
    out_music = music[start*1000: cut_end]

    out_music.export(out_f=out_file)  
    print(f"export to {out_file} success")
    print('done')
    pass


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-i','--in-file', type=str, required=True, help='input audio file path')
    parser.add_argument('-s','--start', type=float, default=0.0, help='start time in seconds')
    parser.add_argument('-e','--end', type=float, default=None, help='end time in seconds')
    parser.add_argument('-o','--out-file', type=str, help='output audio file path')
    args = parser.parse_args()
    print(args)
    src_path = r'./open.mp3' 
    cut_mp3(filepath=args.in_file,start=args.start,end=args.end,out_file=args.out_file)

