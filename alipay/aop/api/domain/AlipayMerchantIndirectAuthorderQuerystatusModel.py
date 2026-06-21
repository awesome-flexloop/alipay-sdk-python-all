#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectAuthorderQuerystatusModel(AlipayModel):
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
