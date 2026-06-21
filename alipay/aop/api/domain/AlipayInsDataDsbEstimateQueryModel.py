#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataDsbEstimateQueryModel(AlipayModel):
    estimate_no: Optional[str] = None
    frame_no: Optional[str] = None
    garage_type: Optional[str] = None
    license_no: Optional[str] = None
