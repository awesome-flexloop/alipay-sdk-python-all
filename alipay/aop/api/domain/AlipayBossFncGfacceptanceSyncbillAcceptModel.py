#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIBillAcceptance import GFAOpenAPIBillAcceptance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfacceptanceSyncbillAcceptModel(AlipayModel):
    bill_acceptance: Optional[GFAOpenAPIBillAcceptance] = None
    open_id: Optional[str] = None
    principal_id: Optional[str] = None
    test_mode: Optional[str] = None
