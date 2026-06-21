#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfcustomerQueryModel(AlipayModel):
    country: Optional[str] = None
    ep_full_name: Optional[str] = None
    ep_name: Optional[str] = None
