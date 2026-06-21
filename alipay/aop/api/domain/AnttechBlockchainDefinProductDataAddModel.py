#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomizeDataObject import CustomizeDataObject
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinProductDataAddModel(AlipayModel):
    biz_type: Optional[str] = None
    data: Optional[CustomizeDataObject] = None
    data_type: Optional[str] = None
