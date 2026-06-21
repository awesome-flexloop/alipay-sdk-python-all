#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNsalesSubactivitySyncModel(AlipayModel):
    status: Optional[str] = None
    sub_activity_id: Optional[str] = None
    sync_memo: Optional[str] = None
