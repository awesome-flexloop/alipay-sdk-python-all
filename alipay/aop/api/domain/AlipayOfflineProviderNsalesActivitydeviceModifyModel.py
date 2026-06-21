#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNsalesActivitydeviceModifyModel(AlipayModel):
    activity_id: Optional[str] = None
    source_sn: Optional[str] = None
    target_sn: Optional[str] = None
