#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoAccessBaseCatalogVO(AlipayModel):
    desc: Optional[str] = None
    node_name: Optional[str] = None
    nodei_d: Optional[str] = None
