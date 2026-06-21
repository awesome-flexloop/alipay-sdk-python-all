#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitInfoDetail import BenefitInfoDetail
from alipay.aop.api.domain.MerchantCard import MerchantCard
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardConsumeSyncModel(AlipayModel):
    act_pay_amount: Optional[str] = None
    card_info: Optional[MerchantCard] = None
    gain_benefit_list: Optional[List[BenefitInfoDetail]] = None
    memo: Optional[str] = None
    shop_code: Optional[str] = None
    swipe_cert_type: Optional[str] = None
    target_card_no: Optional[str] = None
    target_card_no_type: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_name: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
    trade_type: Optional[str] = None
    use_benefit_list: Optional[List[BenefitInfoDetail]] = None
