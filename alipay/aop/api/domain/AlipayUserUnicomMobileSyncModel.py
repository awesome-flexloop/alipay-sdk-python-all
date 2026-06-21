#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserUnicomMobileSyncModel(AlipayModel):
    gmt_status_change: Optional[str] = None
    mobile: Optional[str] = None
    operation_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_name: Optional[str] = None
