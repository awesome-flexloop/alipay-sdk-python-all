#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Precondition(AlipayModel):
    equivalent_relation: Optional[str] = None
    input_param: Optional[str] = None
    output_param: Optional[str] = None
