#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationCustomerSmilepayInitializeModel(AlipayModel):
    service_id: Optional[str] = None
    service_params: Optional[str] = None
    zimmetainfo: Optional[str] = None
