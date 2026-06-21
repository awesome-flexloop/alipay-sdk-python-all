#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EntityAddress import EntityAddress
from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyStationCreateModel(AlipayModel):
    address: Optional[EntityAddress] = None
    adjustable_duration_max: Optional[str] = None
    adjustable_load_max: Optional[str] = None
    construction: Optional[str] = None
    contact_name: Optional[str] = None
    contact_number: Optional[str] = None
    demand_load_max: Optional[str] = None
    electric_account: Optional[str] = None
    operate_date: Optional[str] = None
    owner_entity: Optional[TrustEntityInfo] = None
    peak_shaving_load_max: Optional[str] = None
    product_agreement_code: Optional[str] = None
    rated_power: Optional[str] = None
    service_tel: Optional[str] = None
    station_id: Optional[str] = None
    station_name: Optional[str] = None
    station_type: Optional[str] = None
    transformer_load_max: Optional[str] = None
    transformer_load_min: Optional[str] = None
    valley_filling_load_max: Optional[str] = None
    virtual_account: Optional[str] = None
    voltage_level: Optional[str] = None
