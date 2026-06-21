#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IsvSpiDefinition import IsvSpiDefinition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmServiceInitializeModel(AlipayModel):
    description: Optional[str] = None
    icon: Optional[str] = None
    service_code: Optional[str] = None
    service_name: Optional[str] = None
    service_order_url: Optional[str] = None
    spis: Optional[List[IsvSpiDefinition]] = None
