from core.security import decode_jwt,create_jwt # type: ignore

if __name__ == "__main__":

    user_data={
       "sub":"b.tioui@esisa.ac.ma",
       "role":"admin"
       }
   
    token=create_jwt(user_data)
    print(decode_jwt(token))