#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportNdeviceResourceSendModel(AlipayModel):
    release_type: Optional[str] = None
    resource_channel: Optional[str] = None
    resource_tag: Optional[str] = None
    sn: Optional[str] = None
