#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityParticipateInfo(AlipayModel):
    activity_code: Optional[str] = None
    activity_name: Optional[str] = None
    admited: Optional[str] = None
    has_sign_up: Optional[str] = None
