#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGameopenpromoGamecenteractivityQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    ch_info: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
