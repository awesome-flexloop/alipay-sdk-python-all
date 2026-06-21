#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentContractDictVo(AlipayModel):
    code: Optional[str] = None
    desc: Optional[str] = None
    dict_content: Optional[str] = None
