#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportBikeRightsTriggerModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_no: Optional[str] = None
    open_id: Optional[str] = None
    prize_type: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
