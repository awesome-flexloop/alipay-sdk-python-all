#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TradeFundBill import TradeFundBill
from alipay.aop.api.domain.UserDetailInfo import UserDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaytoolResultDetail(AlipayModel):
    alipay_trade_no: Optional[str] = None
    amount: Optional[str] = None
    fund_bill_list: Optional[List[TradeFundBill]] = None
    gmt_pay: Optional[str] = None
    payer_info: Optional[UserDetailInfo] = None
    paytool_bill_no: Optional[str] = None
    paytool_request_no: Optional[str] = None
    status: Optional[str] = None
    tool_code: Optional[str] = None
