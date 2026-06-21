#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterfaceInfoList(AlipayModel):
    interface_name: Optional[str] = None
    interface_type: Optional[str] = None
    interface_url: Optional[str] = None
