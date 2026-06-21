#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationCustomerAnonymousfacesearchMatchModel(AlipayModel):
    antiattack: Optional[str] = None
    areacode: Optional[str] = None
    authimg: Optional[str] = None
    biz_type: Optional[str] = None
    bizscale: Optional[str] = None
    brandcode: Optional[str] = None
    devicenum: Optional[str] = None
    extinfo: Optional[str] = None
    group: Optional[str] = None
    storecode: Optional[str] = None
    validtimes: Optional[str] = None
