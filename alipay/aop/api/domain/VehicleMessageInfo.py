#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VehicleConditionInfo import VehicleConditionInfo
from alipay.aop.api.domain.VehicleModuleInfo import VehicleModuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleMessageInfo(AlipayModel):
    vehicle_cond_infos: Optional[List[VehicleConditionInfo]] = None
    vehicle_module_infos: Optional[List[VehicleModuleInfo]] = None
