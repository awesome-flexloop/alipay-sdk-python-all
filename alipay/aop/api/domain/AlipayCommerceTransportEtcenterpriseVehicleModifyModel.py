#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtcVehicleInfo import EtcVehicleInfo
from alipay.aop.api.domain.EtcVehicleOwnerInfo import EtcVehicleOwnerInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseVehicleModifyModel(AlipayModel):
    agent_cert_no: Optional[str] = None
    agent_cert_type: Optional[str] = None
    agent_name: Optional[str] = None
    corp_id: Optional[str] = None
    corp_vehicle_id: Optional[str] = None
    vehicle_corp_id: Optional[str] = None
    vehicle_info: Optional[EtcVehicleInfo] = None
    vehicle_owner_info: Optional[EtcVehicleOwnerInfo] = None
