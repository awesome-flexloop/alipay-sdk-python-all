#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardExtendParamsDTO(AlipayModel):
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    open_wallet: Optional[str] = None
