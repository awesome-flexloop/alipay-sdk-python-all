#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvInnermanualinfoNotifyModel(AlipayModel):
    external_reason: Optional[str] = None
    manual_type: Optional[str] = None
    transaction_id: Optional[str] = None
