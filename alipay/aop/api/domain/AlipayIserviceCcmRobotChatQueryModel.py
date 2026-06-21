#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotChatQueryModel(AlipayModel):
    scene_code: Optional[str] = None
    session_id: Optional[str] = None
    visitor_id: Optional[str] = None
