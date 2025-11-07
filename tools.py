import random
adjectives = [
    "机智的", "顽皮的", "懒惰的", "勇敢的", "优雅的", "神秘的", "活泼的", "冷静的", "热情的", "害羞的",
    "乐观的", "悲观的", "谨慎的", "大胆的", "谦虚的", "骄傲的", "诚实的", "狡猾的", "慷慨的", "吝啬的",
    "耐心的", "急躁的", "细心的", "粗心的", "友好的", "好胜的", "幽默的", "严肃的", "浪漫的", "现实的",
    "忠诚的", "背叛的", "可靠的", "不可靠的", "有创造力的", "保守的", "好奇的", "冷漠的", "敏感的", "迟钝的",
    "机智的", "愚蠢的", "理性的", "感性的", "外向的", "内向的", "随和的", "固执的", "体贴的", "自私的", "有野心的",
    "善良的", "话唠的"

]

# 扩展形容词列表到1000个
prefixes = ["超级", "非常", "有点", "特别", "极其", "相当", "十分", "略", "稍微", "极度", "比较"]





# 生成1000个英文名（带中文音译）列表
names = [
    ("Jack", "杰克"), ("Tom", "汤姆"), ("Jerry", "杰瑞"), ("Mike", "迈克"), ("David", "大卫"),
    ("John", "约翰"), ("Robert", "罗伯特"), ("Michael", "迈克尔"), ("William", "威廉"), ("Richard", "理查德"),
    ("Joseph", "约瑟夫"), ("Thomas", "托马斯"), ("Charles", "查尔斯"), ("Christopher", "克里斯托弗"), ("Daniel", "丹尼尔"),
    ("Matthew", "马修"), ("Anthony", "安东尼"), ("Mark", "马克"), ("Paul", "保罗"), ("Steven", "史蒂文"),
    ("Andrew", "安德鲁"), ("Kenneth", "肯尼思"), ("Joshua", "乔舒亚"), ("Kevin", "凯文"), ("Brian", "布莱恩"),
    ("George", "乔治"), ("Timothy", "蒂莫西"), ("Ronald", "罗纳德"), ("Edward", "爱德华"), ("Jason", "杰森"),
    ("Jeffrey", "杰弗里"), ("Ryan", "瑞安"), ("Jacob", "雅各布"), ("Gary", "加里"), ("Nicholas", "尼古拉斯"),
    ("Eric", "埃里克"), ("Jonathan", "乔纳森"), ("Stephen", "斯蒂芬"), ("Larry", "拉里"), ("Justin", "贾斯汀"),
    ("Scott", "斯科特"), ("Brandon", "布兰登"), ("Benjamin", "本杰明"), ("Samuel", "塞缪尔"), ("Gregory", "格雷戈里"),
    ("Alexander", "亚历山大"), ("Frank", "弗兰克"), ("Patrick", "帕特里克"), ("Raymond", "雷蒙德"), ("Jack", "杰克"),
    ("Dennis", "丹尼斯"), ("Jerry", "杰瑞"), ("Tyler", "泰勒"), ("Aaron", "亚伦"), ("Jose", "何塞"),
    ("Adam", "亚当"), ("Nathan", "内森"), ("Henry", "亨利"), ("Douglas", "道格拉斯"), ("Zachary", "扎卡里"),
    ("Peter", "彼得"), ("Kyle", "凯尔"), ("Walter", "沃尔特"), ("Ethan", "伊桑"), ("Jeremy", "杰里米"),
    ("Harold", "哈罗德"), ("Keith", "基思"), ("Christian", "克里斯蒂安"), ("Roger", "罗杰"), ("Noah", "诺亚"),
    ("Gerald", "杰拉尔德"), ("Carl", "卡尔"), ("Terry", "特里"), ("Sean", "肖恩"), ("Austin", "奥斯汀"),
    ("Arthur", "亚瑟"), ("Lawrence", "劳伦斯"), ("Jesse", "杰西"), ("Dylan", "迪伦"), ("Bryan", "布莱恩"),
    ("Joe", "乔"), ("Jordan", "乔丹"), ("Billy", "比利"), ("Bruce", "布鲁斯"), ("Albert", "阿尔伯特"),
    ("Willie", "威利"), ("Gabriel", "加布里埃尔"), ("Logan", "洛根"), ("Alan", "艾伦"), ("Juan", "胡安"),
    ("Wayne", "韦恩"), ("Roy", "罗伊"), ("Ralph", "拉尔夫"), ("Randy", "兰迪"), ("Eugene", "尤金"),
    ("Vincent", "文森特"), ("Russell", "拉塞尔"), ("Elijah", "伊莱贾"), ("Louis", "路易斯"), ("Bobby", "博比"),
    ("Philip", "菲利普"), ("Johnny", "约翰尼"), ("Carlos", "卡洛斯"), ("Victor", "维克多"), ("Johnny", "约翰尼"),
]

# 扩展名字列表到1000个
name_prefixes = ["小", "青年", "老", "圣", "中年", "年轻"]




# 随机打乱列表


# 生成词组（示例：随机生成10个词组）
def create_name():
    random.shuffle(adjectives)
    random.shuffle(names)
    random.shuffle(name_prefixes)
    random.shuffle(prefixes)
    adj = random.choice(adjectives)
    name = random.choice(names)
    pre = random.choice(prefixes)
    suffix = (random.choice(name_prefixes))

    return(f"{pre}{adj}{suffix}{name[1]}")

AlphaBet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H',
            'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
            'Q', 'R', 'S', 'T', 'U','V', 'W', 'X',
            'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f',
            'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
            'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def create_signal():
    res=""
    for i in range(20):
        random.shuffle(AlphaBet)
        res+=random.choice(AlphaBet)
    return res