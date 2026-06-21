#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PartnerDTO import PartnerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeEpayprodProductQueryModel(AlipayModel):
    cooperation_mode: Optional[str] = None
    partner_info: Optional[PartnerDTO] = None
    pay_solution: Optional[str] = None
