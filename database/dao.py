from database.DB_connect import DBConnect

from model.magazzino import Magazzino

from model.rotta import Rotta



class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO


    @staticmethod
    def get_magazzino():

        cnx=DBConnect.get_connection()
        result=[]

        if cnx is None:
            print('database non trovato')

            return None



        cursor=cnx.cursor(dictionary=True)

        try:

            query='Select * from magazzino'

            cursor.execute(query)

            for row in cursor:
                magazzino=Magazzino(
                id=row['id'],
                nome=row['nome'],
                citta=row['citta'])

                result.append(magazzino)

        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod

    def get_tratta(anno_utente):

        cnx=DBConnect.get_connection()
        result=[]

        if cnx is None:
            print('database non trovato')

            return None


        cursor=cnx.cursor(dictionary=True)

        try:

            query='select * from rotta where anno <= %s'

            cursor.execute(query,(anno_utente,))

            for row in cursor:
                rotta=Rotta(
                    id=row['id'],
                    id_magazzino1=row['id_magazzino1'],
                    id_magazzino2=row['id_magazzino2'],
                    distanza=float(row['distanza']),
                    tipo_strada=row['tipo_strada'],
                    anno=row['anno'])

                result.append(rotta)


        finally:
            cursor.close()
            cnx.close()

        return result































