#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeviceWorkAttach(AlipayModel):
    attachment_name: Optional[str] = None
    attachment_scene: Optional[str] = None
    attachment_type: Optional[str] = None
    attachment_url: Optional[str] = None
