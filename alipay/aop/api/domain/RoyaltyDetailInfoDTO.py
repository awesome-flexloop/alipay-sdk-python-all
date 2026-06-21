#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyDetailInfoDTO(AlipayModel):
    amount: Optional[str] = None
    amount_percentage: Optional[str] = None
    batch_no: Optional[str] = None
    desc: Optional[str] = None
    out_relation_id: Optional[str] = None
    serial_no: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_type: Optional[str] = None
    trans_out: Optional[str] = None
    trans_out_type: Optional[str] = None
