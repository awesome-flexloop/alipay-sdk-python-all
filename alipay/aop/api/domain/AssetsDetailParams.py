#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetsDetailParams(AlipayModel):
    admit: Optional[str] = None
    int_free_info: Optional[str] = None
