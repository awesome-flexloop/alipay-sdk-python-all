#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitInMallReqDTO(AlipayModel):
    live_user_tag: Optional[str] = None
    settled_user_tag: Optional[str] = None
    work_user_tag: Optional[str] = None
