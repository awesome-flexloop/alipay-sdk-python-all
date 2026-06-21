#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataTextdifferenceBaiQueryModel(AlipayModel):
    text_s: Optional[str] = None
    text_t: Optional[str] = None
