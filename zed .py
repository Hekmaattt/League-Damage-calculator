from items import*

skill_path = ["Q", "E", "W", "Q", "Q", "R", "Q", "E", "Q", "E", "R", "E", "E", "W", "W", "R", "W", "W"]


def BaseAD(Level):
    AD = 63 + 3.4*(Level-1)*(0.7025+(0.0175*(Level-1)))
    return AD

def SumItems(*items):
    return [sum(x) for x in zip(*items)]

def BonusAD(*items):
    Total_Stats = SumItems(*items)
    return Total_Stats[0]

def Lethality(*items):
    Total_Stats = SumItems(*items)
    return Total_Stats[1]

def ArmorPen(*items):
    Total_Stats = SumItems(*items)
    return Total_Stats[7]

def ShadowSlash(Level,Bonus_AD):
    e_rank = min(5,skill_path[:Level].count("E"))
    return 0.7*Bonus_AD+70+22.5*(e_rank-1)

def RazorShuriken(Level,Bonus_AD):
    q_rank = min(5,skill_path[:Level].count("Q"))
    return Bonus_AD+80+40*(q_rank-1)

def PreMitigationDamage(Level,HP,*items):

    if Level<7:
        Passive = 0.05
    elif 7<=Level<16:
        Passive = 0.075
    else :
        Passive = 0.1
    
    AD = ShadowSlash(Level,BonusAD(*items))+2*RazorShuriken(Level,BonusAD(*items))+BaseAD(Level)+BonusAD(*items)
    AP = Passive*HP

    if eclipse in items:
        AD=AD+0.08*HP

    if voltaic_cyclosword in items:
        AD=AD+0.08*HP
    
    return AD,AP
    
def PostMitigationDamage(Armor,MR,Level,HP,*items):

    AttackDamage = PreMitigationDamage(Level,HP,*items)[0]
    MagicDamage = PreMitigationDamage(Level,HP,*items)[1]
    Armor=Armor-Armor*ArmorPen(*items)-Lethality(*items)
    
    PostPenAD = AttackDamage*(100/(100+Armor))
    PostPenAP = MagicDamage*(100/(100+MR))
          
    if HP-PostPenAD+BonusAD(*items)<HP/2:
        return PostPenAD+PostPenAP
    else:
        return PostPenAD





print(PostMitigationDamage(100,100,10,2000,serpents_fang,youmuus_ghostblade,seryldas_grudge,maw_of_malmortius))



