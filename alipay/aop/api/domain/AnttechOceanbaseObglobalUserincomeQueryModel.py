#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalUserincomeQueryModel(AlipayModel):
    cloud_provider: Optional[str] = None
    passport_id: Optional[str] = None
    platform_id: Optional[str] = None
    platform_ids: Optional[str] = None
    sale_channel: Optional[str] = None
    year: Optional[str] = None
