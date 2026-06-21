#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchModelConsultModel(AlipayModel):
    model_code: Optional[str] = None
    model_input: Optional[str] = None
    service_key: Optional[str] = None
