#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeNormalpayOrderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_channel: Optional[str] = None
    biz_no: Optional[str] = None
    buyer_info: Optional[str] = None
    card_no: Optional[str] = None
    close_time: Optional[str] = None
    currency_value: Optional[str] = None
    ext_info: Optional[str] = None
    ipid: Optional[str] = None
    iproleid: Optional[str] = None
    order_type: Optional[str] = None
    payee_fund_detail: Optional[str] = None
    payer_fund_detail: Optional[str] = None
    remark: Optional[str] = None
    request_no: Optional[str] = None
    request_time: Optional[str] = None
    seller_info: Optional[str] = None
