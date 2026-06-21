#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Roadinter(AlipayModel):
    direction: Optional[str] = None
    distance: Optional[str] = None
    first_id: Optional[str] = None
    first_name: Optional[str] = None
    location: Optional[str] = None
    second_id: Optional[str] = None
    second_name: Optional[str] = None
