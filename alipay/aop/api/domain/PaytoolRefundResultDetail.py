#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TradeFundBill import TradeFundBill
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaytoolRefundResultDetail(AlipayModel):
    gmt_refund: Optional[str] = None
    paytool_bill_no: Optional[str] = None
    paytool_request_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_fund_bill_list: Optional[List[TradeFundBill]] = None
    status: Optional[str] = None
    tool_code: Optional[str] = None
