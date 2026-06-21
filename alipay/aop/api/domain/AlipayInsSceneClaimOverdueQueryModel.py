#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimOverdueQueryModel(AlipayModel):
    claim_no: Optional[str] = None
    out_order_id: Optional[str] = None
    overdue_no: Optional[str] = None
    partner_org_id: Optional[str] = None
