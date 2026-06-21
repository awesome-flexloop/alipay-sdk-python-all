#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpInvestInfo(AlipayModel):
    approval_date: Optional[str] = None
    holding_rate: Optional[str] = None
    inv_amount: Optional[str] = None
    legal_representative: Optional[str] = None
    name: Optional[str] = None
    old_name: Optional[str] = None
    registe_organ: Optional[str] = None
    registr_id: Optional[str] = None
    registration_state: Optional[str] = None
    tyshxydm: Optional[str] = None
