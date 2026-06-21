#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateContentExtAttribute(AlipayModel):
    accessory_sn: Optional[str] = None
    isv_access_token: Optional[str] = None
    isv_device_version_tag: Optional[str] = None
