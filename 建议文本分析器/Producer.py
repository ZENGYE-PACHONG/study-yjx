class Producer:
    def __init__(self,file_path:str):
        self.file_path = file_path

    def read_file(self) ->str:
        try:
            with open(self.file_path,'r',encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            print("File Not Found")
            return None
        except FileExistsError:
            print("文件不是utf-8请检查格式")
            return None


