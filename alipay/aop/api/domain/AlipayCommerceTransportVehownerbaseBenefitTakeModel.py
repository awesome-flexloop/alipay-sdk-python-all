#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitActionComponents import BenefitActionComponents
from alipay.aop.api.domain.BenefitDeviceInfo import BenefitDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehownerbaseBenefitTakeModel(AlipayModel):
    city_code: Optional[str] = None
    components: Optional[BenefitActionComponents] = None
    device_info: Optional[BenefitDeviceInfo] = None
    open_id: Optional[str] = None
    operation_param_identify: Optional[str] = None
    user_id: Optional[str] = None
