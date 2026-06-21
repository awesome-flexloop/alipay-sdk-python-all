#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FcStarRobotSession(AlipayModel):
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    session_id: Optional[str] = None
