#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationPackageItem(AlipayModel):
    indicators: Optional[str] = None
    name: Optional[str] = None
    spu_id: Optional[str] = None
    vendor_code: Optional[str] = None
