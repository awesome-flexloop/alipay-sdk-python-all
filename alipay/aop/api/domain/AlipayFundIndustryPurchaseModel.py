#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundIndustryPurchaseModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    gmt_pay: Optional[str] = None
    open_id: Optional[str] = None
    openid: Optional[str] = None
    order_timeout: Optional[str] = None
    out_request_no: Optional[str] = None
    user_id: Optional[str] = None
