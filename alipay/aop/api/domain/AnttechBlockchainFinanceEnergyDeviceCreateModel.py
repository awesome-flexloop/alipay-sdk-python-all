#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EntityAddress import EntityAddress
from alipay.aop.api.domain.EntityEnterpriseInfo import EntityEnterpriseInfo
from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyDeviceCreateModel(AlipayModel):
    address: Optional[EntityAddress] = None
    adjustable: Optional[str] = None
    comm_module_no: Optional[str] = None
    controller_only: Optional[str] = None
    device_id: Optional[str] = None
    device_info: Optional[str] = None
    device_name: Optional[str] = None
    device_type: Optional[str] = None
    manufacturer: Optional[EntityEnterpriseInfo] = None
    measurable: Optional[str] = None
    operate_date: Optional[str] = None
    owner_entity: Optional[TrustEntityInfo] = None
    product_agreement_code: Optional[str] = None
    production_model: Optional[str] = None
    rated_power: Optional[str] = None
    rated_voltage: Optional[str] = None
    response_level: Optional[str] = None
    system_id: Optional[str] = None
    timeable: Optional[str] = None
