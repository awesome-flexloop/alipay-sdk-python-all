#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccTransDetail import AccTransDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundBatchTransferModel(AlipayModel):
    acc_detail_list: Optional[List[AccTransDetail]] = None
    batch_no: Optional[str] = None
    billing_address: Optional[str] = None
    biz_code: Optional[str] = None
    biz_scene: Optional[str] = None
    extend_params: Optional[str] = None
    pay_retry: Optional[str] = None
    payer_account: Optional[str] = None
    payer_account_type: Optional[str] = None
    payment_currency: Optional[str] = None
    product_code: Optional[str] = None
    request_value_time: Optional[str] = None
    sign_principal: Optional[str] = None
    total_count: Optional[str] = None
    total_trans_amount: Optional[str] = None
    total_trans_currency: Optional[str] = None
