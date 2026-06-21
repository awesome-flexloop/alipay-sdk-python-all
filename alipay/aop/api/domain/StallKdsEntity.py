#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StallKdsEntity(AlipayModel):
    dinner_type: Optional[str] = None
    kds_id: Optional[str] = None
    kds_name: Optional[str] = None
    kds_type: Optional[str] = None
    print_flag: Optional[str] = None
    printer_id: Optional[str] = None
