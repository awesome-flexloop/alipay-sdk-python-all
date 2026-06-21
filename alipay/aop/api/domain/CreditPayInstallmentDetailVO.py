#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPayChargePricingVO import CreditPayChargePricingVO
from alipay.aop.api.domain.CreditPayClauseVO import CreditPayClauseVO
from alipay.aop.api.domain.CreditPayDiscountVO import CreditPayDiscountVO
from alipay.aop.api.domain.CreditPayIntPricingVO import CreditPayIntPricingVO
from alipay.aop.api.domain.CreditPayRepayVO import CreditPayRepayVO
from alipay.aop.api.domain.CreditPayTermVO import CreditPayTermVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayInstallmentDetailVO(AlipayModel):
    charge_pricing_list: Optional[List[CreditPayChargePricingVO]] = None
    clauses: Optional[List[CreditPayClauseVO]] = None
    discount_info: Optional[CreditPayDiscountVO] = None
    instal_itrv: Optional[str] = None
    instal_type: Optional[str] = None
    installment_id: Optional[str] = None
    int_pricing: Optional[CreditPayIntPricingVO] = None
    render_strategy: Optional[str] = None
    repay_info: Optional[CreditPayRepayVO] = None
    sale_pd_code: Optional[str] = None
    scheme_sign: Optional[str] = None
    term_info: Optional[CreditPayTermVO] = None
