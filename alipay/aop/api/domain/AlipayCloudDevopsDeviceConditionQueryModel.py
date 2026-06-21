#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudDevopsDeviceConditionQueryModel(AlipayModel):
    biz_state: Optional[str] = None
    channel_user_id: Optional[str] = None
    channel_user_tag: Optional[str] = None
    platform: Optional[str] = None
    private_device: Optional[str] = None
    state: Optional[str] = None
    vnc: Optional[str] = None
