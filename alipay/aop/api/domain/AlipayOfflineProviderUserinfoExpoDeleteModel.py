#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderUserinfoExpoDeleteModel(AlipayModel):
    identity_card: Optional[str] = None
    phone: Optional[str] = None
    time_uuid: Optional[str] = None
