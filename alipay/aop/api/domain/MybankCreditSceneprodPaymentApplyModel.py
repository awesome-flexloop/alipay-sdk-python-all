#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneProdPaymentAccountInfo import SceneProdPaymentAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodPaymentApplyModel(AlipayModel):
    amount: Optional[str] = None
    biz_product_code: Optional[str] = None
    biz_type: Optional[str] = None
    cust_name: Optional[str] = None
    drawdown_no: Optional[str] = None
    id_card: Optional[str] = None
    login_account: Optional[str] = None
    mybk_order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    out_param: Optional[str] = None
    out_seq_no: Optional[str] = None
    payee_account_list: Optional[List[SceneProdPaymentAccountInfo]] = None
    payer_account_list: Optional[List[SceneProdPaymentAccountInfo]] = None
    payment_product_code: Optional[str] = None
    user_id: Optional[str] = None
