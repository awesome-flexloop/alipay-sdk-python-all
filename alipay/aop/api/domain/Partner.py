#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Partner(AlipayModel):
    need_seal_entity: Optional[str] = None
    ou: Optional[str] = None
    part_b_addr: Optional[str] = None
    part_b_city: Optional[str] = None
    part_b_country: Optional[str] = None
    part_b_province: Optional[str] = None
    partner_name: Optional[str] = None
