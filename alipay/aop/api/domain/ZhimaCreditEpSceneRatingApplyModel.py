#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneRatingApplyModel(AlipayModel):
    apply_environment: Optional[str] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
