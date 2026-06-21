#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPayChargePricingVO import CreditPayChargePricingVO
from alipay.aop.api.domain.CreditPayClauseVO import CreditPayClauseVO
from alipay.aop.api.domain.CreditPayIntPricingVO import CreditPayIntPricingVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayCompensateDetailVO(AlipayModel):
    charge_pricing_list: Optional[List[CreditPayChargePricingVO]] = None
    clauses: Optional[List[CreditPayClauseVO]] = None
    instal_itrv: Optional[str] = None
    instal_type: Optional[str] = None
    int_pricing: Optional[CreditPayIntPricingVO] = None
