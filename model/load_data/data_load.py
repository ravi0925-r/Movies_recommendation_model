import pickle

def load_data():
    try:

        dataset = pickle.load(open(r'C:\Users\ravig\OneDrive\Desktop\Movies_Rec\data\movies_dataset.pkl','rb'))

        data_index = pickle.load(open(r'C:\Users\ravig\OneDrive\Desktop\Movies_Rec\data\index.pkl','rb'))

        tf_model = pickle.load(open(r'C:\Users\ravig\OneDrive\Desktop\Movies_Rec\data\tf_model.pkl','rb'))

        tf_metrix = pickle.load(open(r'C:\Users\ravig\OneDrive\Desktop\Movies_Rec\data\tf_vec_metrix.pkl','rb'))

        print('data has loaded')

        return dataset , data_index , tf_model , tf_metrix

    except Exception as  e:
        print('error loading data:', e)

load_data()