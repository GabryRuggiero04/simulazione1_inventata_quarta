from database.DB_connect import DBConnect
from model.artist import Artist
from model.genere import Genere


class DAO():
    @staticmethod
    def getDateRange():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT distinct (i.InvoiceDate) 
                        from Invoice i 
                        order by InvoiceDate"""

        cursor.execute(query)

        for row in cursor:
            results.append(row["InvoiceDate"])

        first = results[0]
        last = results[-1]

        cursor.close()
        conn.close()
        return first, last

    @staticmethod
    def allGenre():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query = """ select *
                     from genre g """
        cursor.execute(query)
        for row in cursor:
            result.append(Genere(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def allArtists():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query = """ select *
                         from artist a """
        cursor.execute(query)
        for row in cursor:
            result.append(Artist(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def allNodesId(data1, data2):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query=""" select DISTINCT a.ArtistId 
                    from Album a  
                    join Track t on t.AlbumId =a.AlbumId 
                    join InvoiceLine il  on il.TrackId =t.TrackId 
                    join Invoice i on i.InvoiceId= il.InvoiceId 
                    where i.InvoiceDate BETWEEN %s and %s """
        cursor.execute(query, (data1, data2,))
        for row in cursor:
            result.append(row["ArtistId"])
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def allPossibleEdges(genere):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query = """ SELECT v1.ArtistId as idArtist1, v2.ArtistId as idArtist2, v1.trackArtistGenre1 as peso1, v2.trackArtistGenre2 as peso2
                    from (SELECT a.ArtistId , count(t.trackId) as trackArtistGenre1
                            FROM Album a 
                            join Track t on t.AlbumId  = a.AlbumId 
                            where t.GenreId =%s
                            GROUP BY a.ArtistId) as v1,
                            (SELECT a2.ArtistId , count(t2.trackId) as trackArtistGenre2
                            FROM Album a2 
                            join Track t2 on t2.AlbumId  = a2.AlbumId 
                            where t2.GenreId =%s
                            GROUP BY a2.ArtistId) as v2
                    WHERE v1.ArtistId< v2.ArtistId"""
        cursor.execute(query, (genere,genere,))
        for row in cursor:
            result.append((row["idArtist1"],
                           row["idArtist2"],
                           row["peso1"],
                           row["peso2"]))
        cursor.close()
        conn.close()
        return result






