#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MenuBean(AlipayModel):
    menu_id: Optional[str] = None
    name: Optional[str] = None
    required: Optional[str] = None
    sort: Optional[str] = None
