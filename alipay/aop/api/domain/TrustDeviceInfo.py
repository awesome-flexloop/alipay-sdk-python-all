#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChargeConnectorInfo import ChargeConnectorInfo
from alipay.aop.api.domain.EntityEnterpriseInfo import EntityEnterpriseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustDeviceInfo(AlipayModel):
    adjustable: Optional[str] = None
    charge_device_type: Optional[str] = None
    connector_infos: Optional[List[ChargeConnectorInfo]] = None
    device_type: Optional[str] = None
    electric_account: Optional[str] = None
    electric_meter_no: Optional[str] = None
    manufacturer: Optional[EntityEnterpriseInfo] = None
    operate_status: Optional[str] = None
    rated_power: Optional[str] = None
