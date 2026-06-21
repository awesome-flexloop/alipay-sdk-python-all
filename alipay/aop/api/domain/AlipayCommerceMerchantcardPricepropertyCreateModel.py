#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BreakCosts import BreakCosts
from alipay.aop.api.domain.BreakCostsExemptRule import BreakCostsExemptRule
from alipay.aop.api.domain.CardPeriodPrice import CardPeriodPrice
from alipay.aop.api.domain.CardPropertyCycle import CardPropertyCycle
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardPricepropertyCreateModel(AlipayModel):
    break_costs: Optional[BreakCosts] = None
    break_costs_exempt_rule: Optional[BreakCostsExemptRule] = None
    card_property_cycle: Optional[CardPropertyCycle] = None
    card_template_id: Optional[str] = None
    card_template_name: Optional[str] = None
    card_type: Optional[str] = None
    charge_now: Optional[str] = None
    original_price: Optional[str] = None
    period_price_list: Optional[List[CardPeriodPrice]] = None
    sale_price: Optional[str] = None
