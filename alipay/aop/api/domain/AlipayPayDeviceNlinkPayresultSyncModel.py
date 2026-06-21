#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenPayResult import OpenPayResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayDeviceNlinkPayresultSyncModel(AlipayModel):
    ntoken: Optional[str] = None
    open_pay_result: Optional[OpenPayResult] = None
    paycode: Optional[str] = None
    trade_no: Optional[str] = None
