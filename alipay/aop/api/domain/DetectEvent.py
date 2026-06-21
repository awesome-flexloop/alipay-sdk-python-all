#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EventAttrDTO import EventAttrDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetectEvent(AlipayModel):
    event_attrs: Optional[List[EventAttrDTO]] = None
    event_code: Optional[str] = None
