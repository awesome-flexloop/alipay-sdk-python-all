#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbFqPayInfo(AlipayModel):
    fq_amount: Optional[str] = None
    fq_inst_id: Optional[str] = None
    user_install_num: Optional[str] = None
