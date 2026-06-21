#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpromoactivityEffectModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_time: Optional[str] = None
    dvc_sn: Optional[str] = None
