

##############################################################################
    #DAO PWR DROPDOWN
    @staticmethod
    def allObjectDD():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query = """ select *
                     from genre g """
        cursor.execute(query)
        for row in cursor:
            result.append(Object(**row)) #DTO SE SERVE ANCHE ID DELL'OGGETO
            result.append(row["object"])
        cursor.close()
        conn.close()
        return result

##############################################################################
    @staticmethod
    def allNodes(input1):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query="""  """
        cursor.execute(query, (input1,))
        for row in cursor:
            result.append(row[" "])
        cursor.close()
        conn.close()
        return result


##############################################################################
    @staticmethod
    def allEdges(input1, input2):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        result = []
        query="""  """
        cursor.execute(query, (input1,input2))
        for row in cursor:
            result.append(row[" "])
        cursor.close()
        conn.close()
        return result