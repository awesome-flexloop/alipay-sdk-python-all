#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardCycle import CardCycle
from alipay.aop.api.domain.CardDiscountRecoverRule import CardDiscountRecoverRule
from alipay.aop.api.domain.CardPeriodPrice import CardPeriodPrice
from alipay.aop.api.domain.CardPurchaseNotice import CardPurchaseNotice
from alipay.aop.api.domain.CardUseMethodInfo import CardUseMethodInfo
from alipay.aop.api.domain.LifeserviceItemCalendarPrice import LifeserviceItemCalendarPrice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardTemplateUse(AlipayModel):
    calendar_price: Optional[LifeserviceItemCalendarPrice] = None
    cycle_info: Optional[CardCycle] = None
    discount_recover_rule_info: Optional[CardDiscountRecoverRule] = None
    expire_period: Optional[str] = None
    period_price_list: Optional[List[CardPeriodPrice]] = None
    price_mode: Optional[str] = None
    purchase_notice: Optional[CardPurchaseNotice] = None
    reservation_url: Optional[str] = None
    show_shop: Optional[str] = None
    show_shop_ids: Optional[str] = None
    usable_count: Optional[str] = None
    usable_shop_list: Optional[str] = None
    use_instruction: Optional[str] = None
    use_method: Optional[List[CardUseMethodInfo]] = None
