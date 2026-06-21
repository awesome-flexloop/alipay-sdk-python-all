#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudGeneralsaasFaceFeeChargeModel(AlipayModel):
    certify_no: Optional[str] = None
    merchant_id: Optional[str] = None
    product: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    service_time: Optional[str] = None
