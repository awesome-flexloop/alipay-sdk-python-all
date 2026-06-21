#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinancePfApplySendModel(AlipayModel):
    biz_type: Optional[str] = None
    channel: Optional[str] = None
    financing_id: Optional[str] = None
    parm: Optional[str] = None
    platform_id: Optional[str] = None
