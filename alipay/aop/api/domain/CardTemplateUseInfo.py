#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardCycleInfo import CardCycleInfo
from alipay.aop.api.domain.CardDiscountRecoverRuleInfo import CardDiscountRecoverRuleInfo
from alipay.aop.api.domain.CardPeriodPriceInfo import CardPeriodPriceInfo
from alipay.aop.api.domain.CardUsableShopInfo import CardUsableShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardTemplateUseInfo(AlipayModel):
    cycle_info: Optional[CardCycleInfo] = None
    discount_recover_rule_info: Optional[CardDiscountRecoverRuleInfo] = None
    expire_period: Optional[str] = None
    period_price_list: Optional[List[CardPeriodPriceInfo]] = None
    usable_count: Optional[str] = None
    usable_shop_list: Optional[List[CardUsableShopInfo]] = None
    use_instruction: Optional[str] = None
