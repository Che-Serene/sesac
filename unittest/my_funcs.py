def is_even(num) :
    if type(num) is not int :
        return "정수가 아닙니다"
    match num%2 :
        case 0 :
            return True
        case 1 :
            return False

def get_mean(li) :
    if len(li) != 0 :
        return sum(li)/len(li)
    else :
        return "빈 리스트입니다"
    
def get_max(li) :
    if len(li) != 0 :
        return sorted(li)[-1]
    else :
        return "빈 리스트입니다"
    
def get_min(li) :
    if len(li) != 0 :
        return sorted(li)[0]
    else :
        return "빈 리스트입니다"