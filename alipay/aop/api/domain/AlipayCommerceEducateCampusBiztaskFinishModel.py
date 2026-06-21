#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCampusBiztaskFinishModel(AlipayModel):
    channel_code: Optional[str] = None
    task_bonus: Optional[str] = None
    task_id: Optional[str] = None
    task_type: Optional[str] = None
    user_id: Optional[str] = None
