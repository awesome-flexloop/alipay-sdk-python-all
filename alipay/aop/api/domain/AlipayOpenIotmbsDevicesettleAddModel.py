#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsDevicesettleAddModel(AlipayModel):
    device_company_name: Optional[str] = None
    owner_id: Optional[str] = None
    sns: Optional[str] = None
    source: Optional[str] = None
    unique_id: Optional[str] = None
