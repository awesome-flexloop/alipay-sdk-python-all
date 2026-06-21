#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleDetailInfoDTO(AlipayModel):
    actual_amount: Optional[str] = None
    amount: Optional[str] = None
    settle_entity_id: Optional[str] = None
    settle_entity_type: Optional[str] = None
    summary_dimension: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_type: Optional[str] = None
