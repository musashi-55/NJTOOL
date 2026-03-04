from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    is_senior = models.BooleanField(default=False)

class Dictionary(models.Model):
    keyword = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.keyword

class Customer(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Consultation(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)
    junior_memo = models.TextField(blank=True, null=True)

    carrier1 = models.TextField(blank=True, null=True)
    carrier2 = models.TextField(blank=True, null=True)
    carrier3 = models.TextField(blank=True, null=True)
    carrier4 = models.TextField(blank=True, null=True)
    carrier5 = models.TextField(blank=True, null=True)

    device1 = models.TextField(blank=True, null=True)
    device2 = models.TextField(blank=True, null=True)
    device3 = models.TextField(blank=True, null=True)
    device4 = models.TextField(blank=True, null=True)
    device5 = models.TextField(blank=True, null=True)

    mobileData1 = models.TextField(blank=True, null=True)
    mobileData2 = models.TextField(blank=True, null=True)
    mobileData3 = models.TextField(blank=True, null=True)
    mobileData4 = models.TextField(blank=True, null=True)
    mobileData5 = models.TextField(blank=True, null=True)

    baseCost1 = models.TextField(blank=True, null=True)
    baseCost2 = models.TextField(blank=True, null=True)
    baseCost3 = models.TextField(blank=True, null=True)
    baseCost4 = models.TextField(blank=True, null=True)
    baseCost5 = models.TextField(blank=True, null=True)

    SbaseCost1 = models.TextField(blank=True, null=True)
    SbaseCost2 = models.TextField(blank=True, null=True)
    SbaseCost3 = models.TextField(blank=True, null=True)
    SbaseCost4 = models.TextField(blank=True, null=True)
    SbaseCost5 = models.TextField(blank=True, null=True)

    talkCost1 = models.TextField(blank=True, null=True)
    talkCost2 = models.TextField(blank=True, null=True)
    talkCost3 = models.TextField(blank=True, null=True)
    talkCost4 = models.TextField(blank=True, null=True)
    talkCost5 = models.TextField(blank=True, null=True)

    totalCost1 = models.TextField(blank=True, null=True)
    totalCost2 = models.TextField(blank=True, null=True)
    totalCost3 = models.TextField(blank=True, null=True)
    totalCost4 = models.TextField(blank=True, null=True)
    totalCost5 = models.TextField(blank=True, null=True)

    MNPCount = models.TextField(blank=True, null=True)

    newCarrier1 = models.TextField(blank=True, null=True)
    newCarrier2 = models.TextField(blank=True, null=True)
    newCarrier3 = models.TextField(blank=True, null=True)
    newCarrier4 = models.TextField(blank=True, null=True)
    newCarrier5 = models.TextField(blank=True, null=True)

    SnewCarrier1 = models.TextField(blank=True, null=True)
    SnewCarrier2 = models.TextField(blank=True, null=True)
    SnewCarrier3 = models.TextField(blank=True, null=True)
    SnewCarrier4 = models.TextField(blank=True, null=True)
    SnewCarrier5 = models.TextField(blank=True, null=True)

    newDevice1 = models.TextField(blank=True, null=True)
    newDevice2 = models.TextField(blank=True, null=True)
    newDevice3 = models.TextField(blank=True, null=True)
    newDevice4 = models.TextField(blank=True, null=True)
    newDevice5 = models.TextField(blank=True, null=True)

    SnewDevice1 = models.TextField(blank=True, null=True)
    SnewDevice2 = models.TextField(blank=True, null=True)
    SnewDevice3 = models.TextField(blank=True, null=True)
    SnewDevice4 = models.TextField(blank=True, null=True)
    SnewDevice5 = models.TextField(blank=True, null=True)

    newMobileData1 = models.TextField(blank=True, null=True)
    newMobileData2 = models.TextField(blank=True, null=True)
    newMobileData3 = models.TextField(blank=True, null=True)
    newMobileData4 = models.TextField(blank=True, null=True)
    newMobileData5 = models.TextField(blank=True, null=True)

    SnewMobileData1 = models.TextField(blank=True, null=True)
    SnewMobileData2 = models.TextField(blank=True, null=True)
    SnewMobileData3 = models.TextField(blank=True, null=True)
    SnewMobileData4 = models.TextField(blank=True, null=True)
    SnewMobileData5 = models.TextField(blank=True, null=True)

    newTalkCost1 = models.TextField(blank=True, null=True)
    newTalkCost2 = models.TextField(blank=True, null=True)
    newTalkCost3 = models.TextField(blank=True, null=True)
    newTalkCost4 = models.TextField(blank=True, null=True)
    newTalkCost5 = models.TextField(blank=True, null=True)

    SnewTalkCost1 = models.TextField(blank=True, null=True)
    SnewTalkCost2 = models.TextField(blank=True, null=True)
    SnewTalkCost3 = models.TextField(blank=True, null=True)
    SnewTalkCost4 = models.TextField(blank=True, null=True)
    SnewTalkCost5 = models.TextField(blank=True, null=True)

    card1 = models.TextField(blank=True, null=True)
    card2 = models.TextField(blank=True, null=True)
    card3 = models.TextField(blank=True, null=True)
    card4 = models.TextField(blank=True, null=True)
    card5 = models.TextField(blank=True, null=True)

    Scard1 = models.TextField(blank=True, null=True)
    Scard2 = models.TextField(blank=True, null=True)
    Scard3 = models.TextField(blank=True, null=True)
    Scard4 = models.TextField(blank=True, null=True)
    Scard5 = models.TextField(blank=True, null=True)

    electric1 = models.TextField(blank=True, null=True)
    electric2 = models.TextField(blank=True, null=True)
    electric3 = models.TextField(blank=True, null=True)
    electric4 = models.TextField(blank=True, null=True)
    electric5 = models.TextField(blank=True, null=True)

    Selectric1 = models.TextField(blank=True, null=True)
    Selectric2 = models.TextField(blank=True, null=True)
    Selectric3 = models.TextField(blank=True, null=True)
    Selectric4 = models.TextField(blank=True, null=True)
    Selectric5 = models.TextField(blank=True, null=True)

    family1 = models.TextField(blank=True, null=True)
    family2 = models.TextField(blank=True, null=True)
    family3 = models.TextField(blank=True, null=True)
    family4 = models.TextField(blank=True, null=True)
    family5 = models.TextField(blank=True, null=True)

    Sfamily1 = models.TextField(blank=True, null=True)
    Sfamily2 = models.TextField(blank=True, null=True)
    Sfamily3 = models.TextField(blank=True, null=True)
    Sfamily4 = models.TextField(blank=True, null=True)
    Sfamily5 = models.TextField(blank=True, null=True)

    net1 = models.TextField(blank=True, null=True)
    net2 = models.TextField(blank=True, null=True)
    net3 = models.TextField(blank=True, null=True)
    net4 = models.TextField(blank=True, null=True)
    net5 = models.TextField(blank=True, null=True)

    Snet1 = models.TextField(blank=True, null=True)
    Snet2 = models.TextField(blank=True, null=True)
    Snet3 = models.TextField(blank=True, null=True)
    Snet4 = models.TextField(blank=True, null=True)
    Snet5 = models.TextField(blank=True, null=True)

    newTotalCost1 = models.TextField(blank=True, null=True)
    newTotalCost2 = models.TextField(blank=True, null=True)
    newTotalCost3 = models.TextField(blank=True, null=True)
    newTotalCost4 = models.TextField(blank=True, null=True)
    newTotalCost5 = models.TextField(blank=True, null=True)

    SnewTotalCost1 = models.TextField(blank=True, null=True)
    SnewTotalCost2 = models.TextField(blank=True, null=True)
    SnewTotalCost3 = models.TextField(blank=True, null=True)
    SnewTotalCost4 = models.TextField(blank=True, null=True)
    SnewTotalCost5 = models.TextField(blank=True, null=True)

    downPaymentValue = models.TextField(blank=True, null=True)
    SdownPaymentValue = models.TextField(blank=True, null=True)

    compensationValue = models.TextField(blank=True, null=True)
    ScompensationValue = models.TextField(blank=True, null=True)

    commissionValue = models.TextField(blank=True, null=True)
    ScommissionValue = models.TextField(blank=True, null=True)

    migrationValue = models.TextField(blank=True, null=True)
    SmigrationValue = models.TextField(blank=True, null=True)

    optionValue = models.TextField(blank=True, null=True)
    SoptionValue = models.TextField(blank=True, null=True)

    mailValue = models.TextField(blank=True, null=True)
    SmailValue = models.TextField(blank=True, null=True)

    Gbps = models.TextField(blank=True, null=True)
    SGbps = models.TextField(blank=True, null=True)

    usingWifi = models.TextField(blank=True, null=True)
    SusingWifi = models.TextField(blank=True, null=True)

    order = models.TextField(blank=True, null=True)
    Sorder = models.TextField(blank=True, null=True)

    willGbps = models.TextField(blank=True, null=True)
    SwillGbps = models.TextField(blank=True, null=True)

    willWifi = models.TextField(blank=True, null=True)
    SwillWifi = models.TextField(blank=True, null=True)

    nowCost = models.TextField(blank=True, null=True)
    rack = models.BooleanField(default=False)
    nowRack = models.TextField(blank=True, null=True)

    netCost = models.TextField(blank=True, null=True)

    tokuten1 = models.TextField(blank=True, null=True)
    tokuten2 = models.TextField(blank=True, null=True)
    tokuten3 = models.TextField(blank=True, null=True)

    telCost = models.TextField(blank=True, null=True)
    tvCost = models.TextField(blank=True, null=True)
    router = models.TextField(blank=True, null=True)
    othersOP = models.TextField(blank=True, null=True)

    BBtotalCost = models.TextField(blank=True, null=True)
    BBinstallationCost = models.TextField(blank=True, null=True)
    BBDiscount = models.TextField(blank=True, null=True)
    administrationFee = models.TextField(blank=True, null=True)

    subscribeYear = models.TextField(blank=True, null=True)

    mobilePhone = models.TextField(blank=True, null=True)
    phoneCost = models.TextField(blank=True, null=True)
    cutCost1 = models.TextField(blank=True, null=True)
    cutCost2 = models.TextField(blank=True, null=True)
    kaitori = models.TextField(blank=True, null=True)

    isROM = models.BooleanField(default=False)
    opChanged = models.BooleanField(default=False)
    isIDCard = models.BooleanField(default=False)
    isTonan = models.BooleanField(default=False)
    isAgree = models.BooleanField(default=False)
    isKadenSet = models.BooleanField(default=False)
    iseSIM = models.BooleanField(default=False)
    isRouter = models.BooleanField(default=False)
    isGroup = models.BooleanField(default=False)


    SnowCost = models.TextField(blank=True, null=True)
    Srack = models.BooleanField(default=False)
    SnowRack = models.TextField(blank=True, null=True)

    SnetCost = models.TextField(blank=True, null=True)

    Stokuten1 = models.TextField(blank=True, null=True)
    Stokuten2 = models.TextField(blank=True, null=True)
    Stokuten3 = models.TextField(blank=True, null=True)

    StelCost = models.TextField(blank=True, null=True)
    StvCost = models.TextField(blank=True, null=True)
    Srouter = models.TextField(blank=True, null=True)
    SothersOP = models.TextField(blank=True, null=True)

    SBBtotalCost = models.TextField(blank=True, null=True)
    SBBinstallationCost = models.TextField(blank=True, null=True)
    SBBDiscount = models.TextField(blank=True, null=True)
    SadministrationFee = models.TextField(blank=True, null=True)

    SsubscribeYear = models.TextField(blank=True, null=True)

    SmobilePhone = models.TextField(blank=True, null=True)
    SphoneCost = models.TextField(blank=True, null=True)
    ScutCost1 = models.TextField(blank=True, null=True)
    ScutCost2 = models.TextField(blank=True, null=True)
    Skaitori = models.TextField(blank=True, null=True)

    SisROM = models.BooleanField(default=False)
    SopChanged = models.BooleanField(default=False)
    SisIDCard = models.BooleanField(default=False)
    SisTonan = models.BooleanField(default=False)
    SisAgree = models.BooleanField(default=False)
    SisKadenSet = models.BooleanField(default=False)
    SiseSIM = models.BooleanField(default=False)
    SisRouter = models.BooleanField(default=False)
    SisGroup = models.BooleanField(default=False)

    


    senior_advice = models.TextField(blank=True, null=True)
    
