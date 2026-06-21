#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvSpiDefinition(AlipayModel):
    biz_code: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    spi_endpoint: Optional[str] = None
    spi_ext_property: Optional[str] = None
    spi_key: Optional[str] = None
    spi_name: Optional[str] = None
