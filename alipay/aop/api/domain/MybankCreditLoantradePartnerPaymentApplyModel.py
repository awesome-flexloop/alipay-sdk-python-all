#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaymentAccountInfo import PaymentAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradePartnerPaymentApplyModel(AlipayModel):
    amount: Optional[str] = None
    biz_product_code: Optional[str] = None
    biz_type: Optional[str] = None
    login_account: Optional[str] = None
    mybk_order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    out_param: Optional[str] = None
    out_seq_no: Optional[str] = None
    payee_account_list: Optional[List[PaymentAccountInfo]] = None
    payer_account_list: Optional[List[PaymentAccountInfo]] = None
    payment_product_code: Optional[str] = None
    user_id: Optional[str] = None
