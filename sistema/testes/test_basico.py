# Testes básicos: tempos, bordas e fila. Rodar: python -m unittest discover -s <S>/testes
import os, sys, unittest, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comum import secs, secs_planilha, hms, processo_inicio
import bordas, fila


class Tempos(unittest.TestCase):
    def test_texto(self):
        self.assertEqual(secs('0:01:02'), 62); self.assertEqual(secs('1:02.5'), 62.5); self.assertEqual(hms(3725), '1:02:05')

    def test_numero_e_segundo(self):
        self.assertEqual(secs(0.48), 0.48)

    def test_celula_do_excel(self):
        self.assertEqual(secs_planilha(0.5), 43200); self.assertEqual(secs_planilha(datetime.time(0, 1, 2)), 62)


class Bordas(unittest.TestCase):
    def test_vai_ao_comeco_e_ao_fim_da_frase(self):
        ws = [[0, 0.5, 'Olá.'], [1.0, 1.4, 'Hoje'], [1.5, 2.0, 'vamos'], [2.1, 2.5, 'falar.'], [3.5, 4.0, 'Outra']]
        ini, fim, _ = bordas.ajustar(ws, 1.6, 2.3, cal={'respiro_inicio': 0.2, 'respiro_fim': 0.35})
        self.assertTrue(0.5 <= ini <= 1.0, ini); self.assertTrue(2.5 <= fim < 3.5, fim)


class Fila(unittest.TestCase):
    def test_reconhece_o_processo_certo(self):
        p = processo_inicio(os.getpid()); self.assertIsNotNone(p)
        self.assertTrue(fila.vivo({'pid': os.getpid(), 'pid_inicio': p}))
        self.assertFalse(fila.vivo({'pid': os.getpid(), 'pid_inicio': 'outro'}))
        self.assertFalse(fila.vivo({'pid': None}))


if __name__ == '__main__':
    unittest.main()
