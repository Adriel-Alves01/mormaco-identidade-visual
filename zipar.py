import os, zipfile
src='MORMAÇO · IDENTIDADE VISUAL'; out=src+'.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for root,dirs,files in os.walk(src):
        if not files and not dirs: z.writestr(os.path.relpath(root,'.').replace(os.sep,'/')+'/','')
        for f in files: p=os.path.join(root,f); z.write(p,os.path.relpath(p,'.'))
print(round(os.path.getsize(out)/1e6,1),'MB', len(zipfile.ZipFile(out).namelist()),'itens')
