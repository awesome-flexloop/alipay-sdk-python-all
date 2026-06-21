#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinGuaranteeInst(AlipayModel):
    guarantee_inst_name: Optional[str] = None
    guarantee_inst_short_name: Optional[str] = None
    guarantee_inst_uscc: Optional[str] = None
