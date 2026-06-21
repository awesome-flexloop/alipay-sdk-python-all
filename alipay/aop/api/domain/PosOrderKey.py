#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosOrderKey(AlipayModel):
    dv_sn: Optional[str] = None
    merchant_id: Optional[str] = None
    order_version: Optional[str] = None
    out_biz_no: Optional[str] = None
