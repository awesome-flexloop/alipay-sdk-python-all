#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergySystemCreateModel(AlipayModel):
    adjustable: Optional[str] = None
    operate_date: Optional[str] = None
    owner_entity: Optional[TrustEntityInfo] = None
    product_agreement_code: Optional[str] = None
    rated_power_sum: Optional[str] = None
    response_level: Optional[str] = None
    station_id: Optional[str] = None
    system_id: Optional[str] = None
    system_info: Optional[str] = None
    system_name: Optional[str] = None
    system_status: Optional[str] = None
    system_type: Optional[str] = None
