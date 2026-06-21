#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EntityAddress import EntityAddress
from alipay.aop.api.domain.EntityEnterpriseInfo import EntityEnterpriseInfo
from alipay.aop.api.domain.TrustDeviceInfo import TrustDeviceInfo
from alipay.aop.api.domain.TrustStationInfo import TrustStationInfo
from alipay.aop.api.domain.TrustSystemInfo import TrustSystemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyEntityCreateModel(AlipayModel):
    contact_name: Optional[str] = None
    contact_number: Optional[str] = None
    device_info: Optional[TrustDeviceInfo] = None
    entity_address: Optional[EntityAddress] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
    operate_date: Optional[str] = None
    operator_enterprise: Optional[EntityEnterpriseInfo] = None
    out_entity_id: Optional[str] = None
    owner_enterprise: Optional[EntityEnterpriseInfo] = None
    parent_out_entity_id: Optional[str] = None
    product_agreement_code: Optional[str] = None
    station_info: Optional[TrustStationInfo] = None
    system_info: Optional[TrustSystemInfo] = None
