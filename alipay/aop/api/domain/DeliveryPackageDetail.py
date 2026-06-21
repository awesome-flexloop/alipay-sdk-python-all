#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryPackageDetail(AlipayModel):
    express_code: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    goods_code: Optional[str] = None
    goods_quantity: Optional[str] = None
    package_code: Optional[str] = None
