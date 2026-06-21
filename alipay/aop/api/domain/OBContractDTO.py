#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OBContractDTO(AlipayModel):
    bid: Optional[str] = None
    contract_no: Optional[str] = None
    effective_time: Optional[str] = None
    id: Optional[str] = None
    lead_no: Optional[str] = None
    ma_end_time: Optional[str] = None
    ma_start_time: Optional[str] = None
