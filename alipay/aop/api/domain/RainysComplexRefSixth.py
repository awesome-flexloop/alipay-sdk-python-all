#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainysComplexRefSixth(AlipayModel):
    ob_num: Optional[str] = None
    ob_string: Optional[str] = None
    object_string: Optional[str] = None
