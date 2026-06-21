#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBillDeleteModel(AlipayModel):
    bill_entry_id_list: Optional[str] = None
    community_id: Optional[str] = None
