#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMpointAuthbasePreconsultModel(AlipayModel):
    biz_sub_type: Optional[str] = None
    biz_type: Optional[str] = None
    point: Optional[str] = None
    user_id: Optional[str] = None
