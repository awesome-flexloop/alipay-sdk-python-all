#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoanPayConsultOrder import LoanPayConsultOrder
from alipay.aop.api.domain.LoanPayUser import LoanPayUser
from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanpayAssetConsultModel(AlipayModel):
    alipay_partner_id: Optional[str] = None
    apply_amt: Optional[MultiCurrencyMoneyVO] = None
    order_info: Optional[List[LoanPayConsultOrder]] = None
    payment_sale_pd_code: Optional[str] = None
    platform_type: Optional[str] = None
    sub_platform_type: Optional[str] = None
    user: Optional[LoanPayUser] = None
