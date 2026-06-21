#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGORightConfig(AlipayModel):
    cumulative_preferential_redirect_schema: Optional[str] = None
    custom_benefit_desc: Optional[str] = None
    custom_sub_benefit_desc: Optional[str] = None
