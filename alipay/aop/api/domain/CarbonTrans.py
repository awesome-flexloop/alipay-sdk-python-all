#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarbonTranDetail import CarbonTranDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarbonTrans(AlipayModel):
    carbon_value: Optional[str] = None
    detail_list: Optional[List[CarbonTranDetail]] = None
    trans_date: Optional[str] = None
