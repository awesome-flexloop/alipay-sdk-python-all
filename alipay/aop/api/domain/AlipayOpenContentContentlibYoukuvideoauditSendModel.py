#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenContentContentlibYoukuvideoauditSendModel(AlipayModel):
    action: Optional[str] = None
    ext_info: Optional[str] = None
    old_action: Optional[str] = None
    source: Optional[str] = None
    vid: Optional[str] = None
