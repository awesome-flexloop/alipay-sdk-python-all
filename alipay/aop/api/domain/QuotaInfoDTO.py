#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaInfoDTO(AlipayModel):
    limit_money: Optional[str] = None
    limit_times: Optional[str] = None
    remain_money: Optional[str] = None
    remain_times: Optional[str] = None
    trade_no: Optional[str] = None
