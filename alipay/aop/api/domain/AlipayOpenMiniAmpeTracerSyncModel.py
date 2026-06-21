#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeTracerSyncModel(AlipayModel):
    device_id: Optional[str] = None
    product_id: Optional[str] = None
    spm_a: Optional[str] = None
    spm_b: Optional[str] = None
    spm_c: Optional[str] = None
    spm_d: Optional[str] = None
