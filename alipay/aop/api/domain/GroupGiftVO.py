#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupGiftVO(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    channel: Optional[str] = None
    channel_name: Optional[str] = None
    end_time: Optional[str] = None
    gift_status: Optional[str] = None
    start_time: Optional[str] = None
