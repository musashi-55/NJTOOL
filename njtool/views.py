import random
from django.shortcuts import render,get_object_or_404, redirect
from .models import Dictionary, Customer, Consultation
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

def search_dict(request):
    query = request.GET.get('q', '')
    results = Dictionary.objects.filter(keyword__icontains=query) if query else None
    return render(request, 'njtool/partials/_dict_modal.html', {'results': results, 'query': query})

@login_required
def quiz_view(request):
    carriers =['ドコモ', 'AU', 'ソフトバンク', 'UQ', 'YM', '楽天']
    homenets = ['ドコモ光','ホーム5Gルーター',  'nifty光', 'ソフトバンク光', 'ソフトバンクAir', 'Jcom']
    usephones = ['iPhoneSE3', 'iPhone8', 'iPhone14', 'iPhone16', 'iPhone17', 'iPhone17ProMax', 
                'arrowsWE2', 'らくらくスマホ', 'GalaxyS25', 'GalaxyA25', 'ガラホ']
    runningcosts = ['毎月50GB使っていて8,000円前後', '毎月5GB使っていて5,000円前後', '毎月3GB使っていて2,000円前後', '毎月3GB使っていて1,000円前後']
    needs = ['月額料金を安くしたい', '機種を変えたい（性能は今と同じでいい）', '機種を変えたい（性能も上げたい）', 
             '10万円以上の家電購入と同時にSIM変えると安くなるって聞いた']
    
    context = {
        'carrier': random.choice(carriers),
        'homenet': random.choice(homenets),
        'usephone': random.choice(usephones),
        'runningcost': random.choice(runningcosts),
        'need': random.choice(needs)
    }
    return render(request, 'njtool/quiz.html', context)

@login_required
def home(request):
    customers = Customer.objects.all().order_by('-created_at')
    return render(request, 'njtool/home.html', {'customers': customers})

def add_customer(request):
    if request.method == 'POST':
        new_customer = Customer.objects.create(name="新規のお客様")
        Consultation.objects.create(customer=new_customer)
    return redirect('home')

def consult_detail(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    consult = customer.consultation

    if request.method == 'POST':
        if 'customer_name' in request.POST:
            customer.name = request.POST.get('customer_name')
            customer.save()
            

        new_name = request.POST.get('customer_name')
        if new_name:
            customer.name = new_name
            customer.save()

        if request.user.is_senior:
            consult.senior_advice = request.POST.get('senior_advice')

            consult.SnewCarrier1 = request.POST.get('SnewCarrier1')
            consult.SnewCarrier2 = request.POST.get('SnewCarrier2')
            consult.SnewCarrier3 = request.POST.get('SnewCarrier3')
            consult.SnewCarrier4 = request.POST.get('SnewCarrier4')
            consult.SnewCarrier5 = request.POST.get('SnewCarrier5')
            consult.SnewDevice1 = request.POST.get('SnewDevice1')
            consult.SnewDevice2 = request.POST.get('SnewDevice2')
            consult.SnewDevice3 = request.POST.get('SnewDevice3')
            consult.SnewDevice4 = request.POST.get('SnewDevice4')
            consult.SnewDevice5 = request.POST.get('SnewDevice5')
            consult.SnewMobileData1 = request.POST.get('SnewMobileData1')
            consult.SnewMobileData2 = request.POST.get('SnewMobileData2')
            consult.SnewMobileData3 = request.POST.get('SnewMobileData3')
            consult.SnewMobileData4 = request.POST.get('SnewMobileData4')
            consult.SnewMobileData5 = request.POST.get('SnewMobileData5')
            consult.SbaseCost1 = request.POST.get('SbaseCost1')
            consult.SbaseCost2 = request.POST.get('SbaseCost2')
            consult.SbaseCost3 = request.POST.get('SbaseCost3')
            consult.SbaseCost4 = request.POST.get('SbaseCost4')
            consult.SbaseCost5 = request.POST.get('SbaseCost5')
            consult.SnewTalkCost1 = request.POST.get('SnewTalkCost1')
            consult.SnewTalkCost2 = request.POST.get('SnewTalkCost2')
            consult.SnewTalkCost3 = request.POST.get('SnewTalkCost3')
            consult.SnewTalkCost4 = request.POST.get('SnewTalkCost4')
            consult.SnewTalkCost5 = request.POST.get('SnewTalkCost5')
            consult.Scard1 = request.POST.get('Scard1')
            consult.Scard2 = request.POST.get('Scard2')
            consult.Scard3 = request.POST.get('Scard3')
            consult.Scard4 = request.POST.get('Scard4')
            consult.Scard5 = request.POST.get('Scard5')
            consult.Selectric1 = request.POST.get('Selectric1')
            consult.Selectric2 = request.POST.get('Selectric2')
            consult.Selectric3 = request.POST.get('Selectric3')
            consult.Selectric4 = request.POST.get('Selectric4')
            consult.Selectric5 = request.POST.get('Selectric5')
            consult.Sfamily1 = request.POST.get('Sfamily1')
            consult.Sfamily2 = request.POST.get('Sfamily2')
            consult.Sfamily3 = request.POST.get('Sfamily3')
            consult.Sfamily4 = request.POST.get('Sfamily4')
            consult.Sfamily5 = request.POST.get('Sfamily5')
            consult.Snet1 = request.POST.get('Snet1')
            consult.Snet2 = request.POST.get('Snet2')
            consult.Snet3 = request.POST.get('Snet3')
            consult.Snet4 = request.POST.get('Snet4')
            consult.Snet5 = request.POST.get('Snet5')
            consult.SnewTotalCost1 = request.POST.get('SnewTotalCost1')
            consult.SnewTotalCost2 = request.POST.get('SnewTotalCost2')
            consult.SnewTotalCost3 = request.POST.get('SnewTotalCost3')
            consult.SnewTotalCost4 = request.POST.get('SnewTotalCost4')
            consult.SnewTotalCost5 = request.POST.get('SnewTotalCost5')
            consult.SdownPaymentValue = request.POST.get('SdownPaymentValue')
            consult.ScompensationValue = request.POST.get('ScompensationValue')
            consult.ScommissionValue = request.POST.get('ScommissionValue')
            consult.SmigrationValue = request.POST.get('SmigrationValue')
            consult.SoptionValue = request.POST.get('SoptionValue')
            consult.SmailValue = request.POST.get('SmailValue')
            consult.SGbps = request.POST.get('SGbps')
            consult.SusingWifi = request.POST.get('SusingWifi')
            consult.Sorder = request.POST.get('Sorder')
            consult.SwillGbps = request.POST.get('SwillGbps')
            consult.SwillWifi = request.POST.get('SwillWifi')
            consult.SnowCost = request.POST.get('SnowCost')
            consult.Srack = request.POST.get('Srack') == 'on'
            consult.SnowRack = request.POST.get('SnowRack')
            consult.SnetCost = request.POST.get('SnetCost')
            consult.Stokuten1 = request.POST.get('Stokuten1')
            consult.Stokuten2 = request.POST.get('Stokuten2')
            consult.Stokuten3 = request.POST.get('Stokuten3')
            consult.StelCost = request.POST.get('StelCost')
            consult.StvCost = request.POST.get('StvCost')
            consult.Srouter = request.POST.get('Srouter')
            consult.SothersOP = request.POST.get('SothersOP')
            consult.SBBtotalCost = request.POST.get('SBBtotalCost')
            consult.SBBinstallationCost = request.POST.get('SBBinstallationCost')
            consult.SBBDiscount = request.POST.get('SBBDiscount')
            consult.SadministrationFee = request.POST.get('SadministrationFee')
            consult.SsubscribeYear = request.POST.get('SsubscribeYear')
            consult.SmobilePhone = request.POST.get('SmobilePhone')
            consult.SphoneCost = request.POST.get('SphoneCost')
            consult.ScutCost1 = request.POST.get('ScutCost1')
            consult.ScutCost2 = request.POST.get('ScutCost2')
            consult.Skaitori = request.POST.get('Skaitori')
            consult.SisROM = request.POST.get('SisROM') == 'on'
            consult.SopChanged = request.POST.get('SopChanged') == 'on'
            consult.SisIDCard = request.POST.get('SisIDCard') == 'on'
            consult.SisTonan = request.POST.get('SisTonan') == 'on'
            consult.SisAgree = request.POST.get('SisAgree') == 'on'
            consult.SisKadenSet = request.POST.get('SisKadenSet') == 'on'
            consult.SiseSIM = request.POST.get('SiseSIM') == 'on'
            consult.SisRouter = request.POST.get('SisRouter') == 'on'
            consult.SisGroup = request.POST.get('SisGroup') == 'on'

        else:
            consult.junior_memo = request.POST.get('junior_memo')

            consult.carrier1 = request.POST.get('carrier1')
            consult.carrier2 = request.POST.get('carrier2')
            consult.carrier3 = request.POST.get('carrier3')
            consult.carrier4 = request.POST.get('carrier4')
            consult.carrier5 = request.POST.get('carrier5')

            consult.device1 = request.POST.get('device1')
            consult.device2 = request.POST.get('device2')
            consult.device3 = request.POST.get('device3')
            consult.device4 = request.POST.get('device4')
            consult.device5 = request.POST.get('device5')

            consult.mobileData1 = request.POST.get('mobileData1')
            consult.mobileData2 = request.POST.get('mobileData2')
            consult.mobileData3 = request.POST.get('mobileData3')
            consult.mobileData4 = request.POST.get('mobileData4')
            consult.mobileData5 = request.POST.get('mobileData5')

            consult.talkCost1 = request.POST.get('talkCost1')
            consult.talkCost2 = request.POST.get('talkCost2')
            consult.talkCost3 = request.POST.get('talkCost3')
            consult.talkCost4 = request.POST.get('talkCost4')
            consult.talkCost5 = request.POST.get('talkCost5')

            consult.totalCost1 = request.POST.get('totalCost1')
            consult.totalCost2 = request.POST.get('totalCost2')
            consult.totalCost3 = request.POST.get('totalCost3')
            consult.totalCost4 = request.POST.get('totalCost4')
            consult.totalCost5 = request.POST.get('totalCost5')

            consult.MNPCount = request.POST.get('MNPCount')

            consult.newCarrier1 = request.POST.get('newCarrier1')
            consult.newCarrier2 = request.POST.get('newCarrier2')
            consult.newCarrier3 = request.POST.get('newCarrier3')
            consult.newCarrier4 = request.POST.get('newCarrier4')
            consult.newCarrier5 = request.POST.get('newCarrier5')

            consult.newDevice1 = request.POST.get('newDevice1')
            consult.newDevice2 = request.POST.get('newDevice2')
            consult.newDevice3 = request.POST.get('newDevice3')
            consult.newDevice4 = request.POST.get('newDevice4')
            consult.newDevice5 = request.POST.get('newDevice5')



            consult.newMobileData1 = request.POST.get('newMobileData1')
            consult.newMobileData2 = request.POST.get('newMobileData2')
            consult.newMobileData3 = request.POST.get('newMobileData3')
            consult.newMobileData4 = request.POST.get('newMobileData4')
            consult.newMobileData5 = request.POST.get('newMobileData5')


            consult.baseCost1 = request.POST.get('baseCost1')
            consult.baseCost2 = request.POST.get('baseCost2')
            consult.baseCost3 = request.POST.get('baseCost3')
            consult.baseCost4 = request.POST.get('baseCost4')
            consult.baseCost5 = request.POST.get('baseCost5')


            consult.newTalkCost1 = request.POST.get('newTalkCost1')
            consult.newTalkCost2 = request.POST.get('newTalkCost2')
            consult.newTalkCost3 = request.POST.get('newTalkCost3')
            consult.newTalkCost4 = request.POST.get('newTalkCost4')
            consult.newTalkCost5 = request.POST.get('newTalkCost5')


            consult.card1 = request.POST.get('card1')
            consult.card2 = request.POST.get('card2')
            consult.card3 = request.POST.get('card3')
            consult.card4 = request.POST.get('card4')
            consult.card5 = request.POST.get('card5')


            consult.electric1 = request.POST.get('electric1')
            consult.electric2 = request.POST.get('electric2')
            consult.electric3 = request.POST.get('electric3')
            consult.electric4 = request.POST.get('electric4')
            consult.electric5 = request.POST.get('electric5')


            consult.family1 = request.POST.get('family1')
            consult.family2 = request.POST.get('family2')
            consult.family3 = request.POST.get('family3')
            consult.family4 = request.POST.get('family4')
            consult.family5 = request.POST.get('family5')


            consult.net1 = request.POST.get('net1')
            consult.net2 = request.POST.get('net2')
            consult.net3 = request.POST.get('net3')
            consult.net4 = request.POST.get('net4')
            consult.net5 = request.POST.get('net5')


            consult.newTotalCost1 = request.POST.get('newTotalCost1')
            consult.newTotalCost2 = request.POST.get('newTotalCost2')
            consult.newTotalCost3 = request.POST.get('newTotalCost3')
            consult.newTotalCost4 = request.POST.get('newTotalCost4')
            consult.newTotalCost5 = request.POST.get('newTotalCost5')


            consult.downPaymentValue = request.POST.get('downPaymentValue')

            consult.compensationValue = request.POST.get('compensationValue')

            consult.commissionValue = request.POST.get('commissionValue')

            consult.migrationValue = request.POST.get('migrationValue')

            consult.optionValue = request.POST.get('optionValue')

            consult.mailValue = request.POST.get('mailValue')

            consult.Gbps = request.POST.get('Gbps')

            consult.usingWifi = request.POST.get('usingWifi')

            consult.order = request.POST.get('order')

            consult.willGbps = request.POST.get('willGbps')

            consult.willWifi = request.POST.get('willWifi')

            consult.nowCost = request.POST.get('nowCost')
            consult.rack = request.POST.get('rack') == 'on'
            consult.nowRack = request.POST.get('nowRack')

            consult.netCost = request.POST.get('netCost')

            consult.tokuten1 = request.POST.get('tokuten1')
            consult.tokuten2 = request.POST.get('tokuten2')
            consult.tokuten3 = request.POST.get('tokuten3')

            consult.telCost = request.POST.get('telCost')
            consult.tvCost = request.POST.get('tvCost')
            consult.router = request.POST.get('router')
            consult.othersOP = request.POST.get('othersOP')

            consult.BBtotalCost = request.POST.get('BBtotalCost')
            consult.BBinstallationCost = request.POST.get('BBinstallationCost')
            consult.BBDiscount = request.POST.get('BBDiscount')
            consult.administrationFee = request.POST.get('administrationFee')

            consult.subscribeYear = request.POST.get('subscribeYear')

            consult.mobilePhone = request.POST.get('mobilePhone')
            consult.phoneCost = request.POST.get('phoneCost')
            consult.cutCost1 = request.POST.get('cutCost1')
            consult.cutCost2 = request.POST.get('cutCost2')
            consult.kaitori = request.POST.get('kaitori')

            consult.isROM = request.POST.get('isROM') == 'on'
            consult.opChanged = request.POST.get('opChanged') == 'on'
            consult.isIDCard = request.POST.get('isIDCard') == 'on'
            consult.isTonan = request.POST.get('isTonan') == 'on'
            consult.isAgree = request.POST.get('isAgree') == 'on'
            consult.isKadenSet = request.POST.get('isKadenSet') == 'on'
            consult.iseSIM = request.POST.get('iseSIM') == 'on'
            consult.isRouter = request.POST.get('isRouter') == 'on'
            consult.isGroup = request.POST.get('isGroup') == 'on'

        consult.save()
    return render(request, 'njtool/partials/_consultation.html', {'customer': customer, 'consult': consult})

def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    customer.delete()
    return redirect('home')