import os,json,zipfile,glob,shutil
R='G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/';B=R+'03_modelos_3d_e_animacoes/02_personagens_e_animacoes/players/'
F={'ma':'masculino_a/masculino_a_%s','mb':'masculino_b/masculino_b_%s','mc':'masculino_c/masculino_c_%s','fa':'feminino_a/feminino_%s_a','fb':'feminino_b/feminino_%s_b','fc':'feminino_c/feminino_%s_c'}
for k in F:
  for n in ('pleno','senior'):
    P=B+F[k]%n;c=json.load(open(f'{R}11_codigo_fonte/v141/anim_beber/player-{k}-{n}/relatorio.json',encoding='utf-8'))['corpo'];nome=c.replace('\\','/').split('/')[-1];d=f'fbx/jogador_{k}_{n}.fbx'
    if os.path.exists(P+'/'+nome):shutil.copyfile(P+'/'+nome,d)
    else:
      for z in glob.glob(P+'/*.zip'):
        with zipfile.ZipFile(z) as f:
          a=[x for x in f.namelist() if os.path.basename(x)==nome]
          if a:open(d,'wb').write(f.read(a[0]));break
    print(d,os.path.getsize(d))
