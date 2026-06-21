#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CaptureCreateOrder import CaptureCreateOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSettleCaptureCreateModel(AlipayModel):
    capture_create_order_list: Optional[List[CaptureCreateOrder]] = None
