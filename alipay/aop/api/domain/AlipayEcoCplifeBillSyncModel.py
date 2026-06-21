#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBillSyncModel(AlipayModel):
    bill_entry_id: Optional[str] = None
    community_id: Optional[str] = None
    new_deadline: Optional[str] = None
    new_entry_amount: Optional[str] = None
    operate_type: Optional[str] = None
