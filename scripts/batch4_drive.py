import subprocess, json, os
CLI='/opt/hatch/bin/hatch_gws_cli'; PARENT='18D808gU-LwrQJl9pX2soaciz7XRYdErM'
F=os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files')
packs=[
 ('2026-12-21 - Firewall Hi Hack Cisco VPN On Hai Toh 10-10 Khatra','AIVI-Long-Cisco-Firewall-VPN-Khatra'),
 ('2026-12-21 - Firewall Hi Hack Cisco VPN 10-10 Khatra Short','AIVI-Short-Cisco-Firewall-VPN-Khatra'),
 ('2026-12-21 - Photo Upload Se Server Hack GitLab ExifTool Khatra','AIVI-Short-GitLab-ExifTool-Photo-Upload'),
]
out={}
for folder,base in packs:
    r=subprocess.run([CLI,'drive','files','create','--params','{"ignoreDefaultVisibility":true}','--json',json.dumps({'name':folder,'mimeType':'application/vnd.google-apps.folder','parents':[PARENT]})],capture_output=True,text=True)
    fid=json.loads(r.stdout)['id']; out[folder]=fid; print(folder,fid)
    for src,name in [(f'{base}.mp4','video.mp4'),(f'{base}-Thumbnail.jpg','thumbnail.jpg'),(f'{base}-Upload-Pack.txt','upload-pack.txt')]:
        r=subprocess.run([CLI,'drive','+upload',os.path.join(F,src),'--parent',fid,'--name',name],capture_output=True,text=True)
        print(' ',name,r.stdout.strip()[:200],r.stderr.strip()[:200])
json.dump(out,open(os.path.expanduser('~/workspace/batch4-drive.json'),'w'))
print('DRIVE_DONE')
