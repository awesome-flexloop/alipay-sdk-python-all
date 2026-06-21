#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConvertedEventDetail(AlipayModel):
    converted_event: Optional[str] = None
    converted_event_name: Optional[str] = None
