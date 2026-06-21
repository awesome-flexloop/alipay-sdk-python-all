#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveAnchorAccesstokenApplyModel(AlipayModel):
    access_token: Optional[str] = None
    action: Optional[str] = None
    public_id: Optional[str] = None
