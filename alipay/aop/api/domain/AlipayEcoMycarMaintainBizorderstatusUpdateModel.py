#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainBizorderstatusUpdateModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    biz_status_txt: Optional[str] = None
    industry_code: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_company: Optional[str] = None
    logistics_no: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    pay_account: Optional[str] = None
    pay_time: Optional[str] = None
    sender_addr: Optional[str] = None
