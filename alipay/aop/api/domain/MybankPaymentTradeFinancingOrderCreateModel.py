#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeFinancingOrderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_channel: Optional[str] = None
    biz_no: Optional[str] = None
    card_no: Optional[str] = None
    currency_value: Optional[str] = None
    ext_partner: Optional[str] = None
    goods_info: Optional[str] = None
    member_id: Optional[str] = None
    order_close_time: Optional[str] = None
    order_ext: Optional[str] = None
    order_type: Optional[str] = None
    payee_fund_detail: Optional[str] = None
    payer_fund_detail: Optional[str] = None
    remark: Optional[str] = None
    request_no: Optional[str] = None
    request_time: Optional[str] = None
    tnt_inst_id: Optional[str] = None
