#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RtcBaseInfo(AlipayModel):
    channel_id: Optional[str] = None
    rtc_app_id: Optional[str] = None
    rtc_token: Optional[str] = None
    rtc_user_id: Optional[str] = None
    session_id: Optional[str] = None
