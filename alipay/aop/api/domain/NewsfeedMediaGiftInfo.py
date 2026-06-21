#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsfeedMediaGiftInfo(AlipayModel):
    action: Optional[str] = None
    adr_height: Optional[str] = None
    adr_thumb: Optional[str] = None
    adr_width: Optional[str] = None
    ios_height: Optional[str] = None
    ios_thumb: Optional[str] = None
    ios_width: Optional[str] = None
    theme: Optional[str] = None
    type: Optional[str] = None
