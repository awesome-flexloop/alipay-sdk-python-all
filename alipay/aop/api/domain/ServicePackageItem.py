#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServicePackageItem(AlipayModel):
    rights_id: Optional[str] = None
    rights_name: Optional[str] = None
    rights_type: Optional[str] = None
    spec_quantity: Optional[str] = None
    spec_quantity_left: Optional[str] = None
    spec_type: Optional[str] = None
