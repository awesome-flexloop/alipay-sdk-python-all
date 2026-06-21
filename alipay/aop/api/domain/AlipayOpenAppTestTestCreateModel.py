#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestTestCreateModel(AlipayModel):
    address: Optional[str] = None
    latitude: Optional[AccessParams] = None
    longitude: Optional[str] = None
