#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocOperatonconfirmOnlineModel(AlipayModel):
    confirm_code: Optional[str] = None
    verify_event_id: Optional[str] = None
