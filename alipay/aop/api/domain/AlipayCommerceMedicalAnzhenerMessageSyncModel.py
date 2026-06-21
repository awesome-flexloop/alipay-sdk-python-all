#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAnzhenerMessageSyncModel(AlipayModel):
    open_id: Optional[str] = None
    principal_id: Optional[str] = None
    role: Optional[str] = None
