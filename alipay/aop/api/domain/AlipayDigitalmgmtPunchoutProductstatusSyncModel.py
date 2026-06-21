#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPunchoutProductstatusSyncModel(AlipayModel):
    desc: Optional[str] = None
    message_id: Optional[str] = None
    source: Optional[str] = None
    source_id: Optional[str] = None
    source_type: Optional[str] = None
    status: Optional[str] = None
    supplier_name: Optional[str] = None
    tenant_id: Optional[str] = None
