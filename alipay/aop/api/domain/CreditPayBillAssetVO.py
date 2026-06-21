#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPayAssetBaseVO import CreditPayAssetBaseVO
from alipay.aop.api.domain.CreditPayChargePricingVO import CreditPayChargePricingVO
from alipay.aop.api.domain.CreditPayClauseVO import CreditPayClauseVO
from alipay.aop.api.domain.CreditPayDiscountVO import CreditPayDiscountVO
from alipay.aop.api.domain.CreditPayIntPricingVO import CreditPayIntPricingVO
from alipay.aop.api.domain.CreditPayRepayVO import CreditPayRepayVO
from alipay.aop.api.domain.CreditPayTermVO import CreditPayTermVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayBillAssetVO(AlipayModel):
    allow_part_prepayment: Optional[str] = None
    allow_prepayment: Optional[str] = None
    base_info: Optional[CreditPayAssetBaseVO] = None
    bill_account_day: Optional[str] = None
    bill_account_day_unit: Optional[str] = None
    bill_pd_code: Optional[str] = None
    charge_pricing_list: Optional[List[CreditPayChargePricingVO]] = None
    clauses: Optional[List[CreditPayClauseVO]] = None
    discount_info: Optional[CreditPayDiscountVO] = None
    int_pricing: Optional[CreditPayIntPricingVO] = None
    repay_info: Optional[CreditPayRepayVO] = None
    term_info: Optional[CreditPayTermVO] = None
