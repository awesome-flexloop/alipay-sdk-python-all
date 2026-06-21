#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityParticipateInfo import ActivityParticipateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NfcDeviceActivityInfo(AlipayModel):
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    dvc_participate_info_list: Optional[List[ActivityParticipateInfo]] = None
