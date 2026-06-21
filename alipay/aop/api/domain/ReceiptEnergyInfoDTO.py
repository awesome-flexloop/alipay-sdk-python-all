#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnergyGeneratedDTO import EnergyGeneratedDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptEnergyInfoDTO(AlipayModel):
    code: Optional[str] = None
    energy_generated: Optional[List[EnergyGeneratedDTO]] = None
    full_energy: Optional[str] = None
    out_biz_no: Optional[str] = None
    retryable: Optional[str] = None
    success: Optional[str] = None
