#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderBundmeetingPassNotifyModel(AlipayModel):
    action: Optional[str] = None
    activity_uuid: Optional[str] = None
    appoint_time_uuid: Optional[str] = None
    forum_uuid: Optional[str] = None
    other_info: Optional[str] = None
    post_info: Optional[str] = None
    scene: Optional[str] = None
    status: Optional[str] = None
    uuid: Optional[str] = None
