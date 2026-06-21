#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CPBillModifySet import CPBillModifySet
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBillModifyModel(AlipayModel):
    bill_entry_list: Optional[List[CPBillModifySet]] = None
    community_id: Optional[str] = None
