#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoAttrs import ExtInfoAttrs
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OtherInfo(AlipayModel):
    ext_info_attrs: Optional[List[ExtInfoAttrs]] = None
    medical_insurance: Optional[str] = None
