#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntiepLinkedmallenergyReturnModel(AlipayModel):
    biz_id: Optional[str] = None
    deducted_request_id: Optional[str] = None
    lm_order_id: Optional[str] = None
    open_id: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
