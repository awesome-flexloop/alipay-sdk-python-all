#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Attach(AlipayModel):
    file_location: Optional[str] = None
    file_name: Optional[str] = None
