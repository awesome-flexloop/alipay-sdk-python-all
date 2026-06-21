#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingInsuresignQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    cert_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
