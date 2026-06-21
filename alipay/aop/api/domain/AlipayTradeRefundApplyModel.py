#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiRefundFundDetailPojo import OpenApiRefundFundDetailPojo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRefundApplyModel(AlipayModel):
    extend_params: Optional[str] = None
    operator_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_fund_details: Optional[List[OpenApiRefundFundDetailPojo]] = None
    refund_reason: Optional[str] = None
    store_id: Optional[str] = None
    terminal_id: Optional[str] = None
    trade_no: Optional[str] = None
