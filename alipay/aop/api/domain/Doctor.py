#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Doctor(AlipayModel):
    describe: Optional[str] = None
    head: Optional[str] = None
    link: Optional[str] = None
