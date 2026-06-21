#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RefundExtendParams import RefundExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePageRefundModel(AlipayModel):
    biz_type: Optional[str] = None
    extend_params: Optional[RefundExtendParams] = None
    operator_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    store_id: Optional[str] = None
    terminal_id: Optional[str] = None
    trade_no: Optional[str] = None
