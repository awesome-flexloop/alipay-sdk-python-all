#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageCdsRefreshModel(AlipayModel):
    content: Optional[str] = None
    envid: Optional[str] = None
    operator: Optional[str] = None
    operatortype: Optional[str] = None
