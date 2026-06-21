#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDeviceModel(AlipayModel):
    category_id: Optional[str] = None
    connection_types: Optional[str] = None
    connection_url: Optional[str] = None
    decription: Optional[str] = None
    icon: Optional[str] = None
    manufacturer: Optional[str] = None
    model_id: Optional[str] = None
    model_name: Optional[str] = None
