#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceSaveTaxFileDTO(AlipayModel):
    file_name: Optional[str] = None
    file_size: Optional[str] = None
    resource_id: Optional[str] = None
