#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConferenceInfo(AlipayModel):
    duration: Optional[str] = None
    remaining_duration: Optional[str] = None
    remaining_scheduled_start_duration: Optional[str] = None
    status: Optional[str] = None
    video_conference_id: Optional[str] = None
