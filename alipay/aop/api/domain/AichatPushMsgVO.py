#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AichatPushMsgVO(AlipayModel):
    msg_content: Optional[str] = None
    msg_id: Optional[str] = None
    scene_id: Optional[str] = None
