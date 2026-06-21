#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CPBillSet import CPBillSet
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBillBatchUploadModel(AlipayModel):
    batch_id: Optional[str] = None
    bill_set: Optional[List[CPBillSet]] = None
    community_id: Optional[str] = None
