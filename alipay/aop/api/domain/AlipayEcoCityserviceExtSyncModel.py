#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SyncData import SyncData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceExtSyncModel(AlipayModel):
    data: Optional[List[SyncData]] = None
    data_type: Optional[str] = None
    user_id: Optional[str] = None
