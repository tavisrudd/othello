"""One-token encoder diagnostic, double precision throughout. Run from C1520."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import ndtr, softmax

ROOT = Path.home()/'.cache/huggingface/hub/models--BAAI--bge-small-en-v1.5/snapshots/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a'
FILES = {'model.safetensors':'3c9f31665447c8911517620762200d2245a2518d6e7208acc78cd9db317e21ad',
         'tokenizer.json':'d241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66',
         'config.json':'094f8e891b932f2000c92cfc663bac4c62069f5d8af5b5278c4306aef3084750'}


def features(positions):
    for file, digest in FILES.items():
        assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest() == digest
    vocab = json.loads((ROOT/'tokenizer.json').read_text())['model']['vocab']
    words = np.array(Path('words.txt').read_text().split()).reshape(8, 8)[:,positions].T.ravel()
    ids = [[vocab['[CLS]'], vocab[w], vocab['[SEP]']] for w in words]
    with (ROOT/'model.safetensors').open('rb') as f:
        header = json.loads(f.read(int.from_bytes(f.read(8), 'little')))
        offset = f.tell()
    def weight(key):
        spec = header[key]
        assert spec['dtype'] == 'F32'
        return np.memmap(ROOT/'model.safetensors', '<f4', 'r',
                         offset+spec['data_offsets'][0], shape=tuple(spec['shape'])).astype(float)

    def norm(x, key):
        y = x-x.mean(-1,keepdims=True)
        return y / np.sqrt((y*y).mean(-1,keepdims=True)+1e-12)*weight(key+'.weight')+weight(key+'.bias')

    x = norm(weight('embeddings.word_embeddings.weight')[ids]+
             weight('embeddings.position_embeddings.weight')[:3]+
             weight('embeddings.token_type_embeddings.weight')[0], 'embeddings.LayerNorm')
    result = []
    for i in range(12):
        prefix = f'encoder.layer.{i}.'
        def dense(y, name):
            return y @ weight(prefix+name+'.weight').T+weight(prefix+name+'.bias')
        q,k,v = [dense(x, 'attention.self.'+key).reshape(-1,3,12,32).transpose(0,2,1,3)
                 for key in ('query','key','value')]
        att = softmax(q @ k.swapaxes(-1,-2)/np.sqrt(32), axis=-1)
        np.testing.assert_allclose(att.sum(-1),1)
        y = (att @ v).transpose(0,2,1,3).reshape(x.shape)
        x = norm(x+dense(y,'attention.output.dense'),prefix+'attention.output.LayerNorm')
        z = dense(x,'intermediate.dense')
        x = norm(x+dense(z*ndtr(z),'output.dense'),prefix+'output.LayerNorm')
        result.append(x[:,0]/np.linalg.norm(x[:,0], axis=1, keepdims=True))
    return np.stack(result)


def ridge(x, lam=.1):
    s, q = x[:16],x[16:]
    b = np.linalg.inv(s@s.T + lam*np.eye(len(s)))
    a = q@s.T@b
    # Independent singular-value expression for the same linear map.
    u,d,vt = np.linalg.svd(s, full_matrices=False)
    np.testing.assert_allclose(a, ((q@vt.T)*(d/(d*d+lam)))@u.T, atol=1e-10)
    return a


def metric(a):
    y = np.tile(np.eye(8),(2,1))
    pred = a@y
    return dict(mse=round(float(np.sum((pred-y)**2)/len(y)),8),
                right=int(np.sum(pred.argmax(1)==y.argmax(1))))


if __name__ == '__main__':
    x = features(range(4))
    np.testing.assert_allclose(x[:,:8],features([0]),atol=1e-10)
    print(json.dumps({str(i+1):metric(ridge(x[i])) for i in (3,11)},sort_keys=True))
