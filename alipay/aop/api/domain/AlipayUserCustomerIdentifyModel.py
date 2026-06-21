#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayUserDeviceInfo import AlipayUserDeviceInfo
from alipay.aop.api.domain.AlipayUserPrincipalInfo import AlipayUserPrincipalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCustomerIdentifyModel(AlipayModel):
    biz_type: Optional[str] = None
    device_info: Optional[AlipayUserDeviceInfo] = None
    ext_info: Optional[str] = None
    principal: Optional[AlipayUserPrincipalInfo] = None
