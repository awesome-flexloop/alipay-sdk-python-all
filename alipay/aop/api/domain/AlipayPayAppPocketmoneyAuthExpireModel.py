#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPocketmoneyAuthExpireModel(AlipayModel):
    device_id: Optional[str] = None
    extra_device_id: Optional[str] = None
    solution_vendor: Optional[str] = None
    vendor_parent_id: Optional[str] = None
