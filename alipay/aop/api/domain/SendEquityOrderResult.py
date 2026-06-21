#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SendSubOrderResult import SendSubOrderResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SendEquityOrderResult(AlipayModel):
    equity_id: Optional[str] = None
    equity_type: Optional[str] = None
    order_id: Optional[str] = None
    order_result_code: Optional[str] = None
    order_result_msg: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    send_sub_order_result: Optional[List[SendSubOrderResult]] = None
    voucher_id: Optional[str] = None
    voucher_url: Optional[str] = None
