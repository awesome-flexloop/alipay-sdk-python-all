#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Apitestjhj import Apitestjhj
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditJhjtestGrayQueryModel(AlipayModel):
    para: Optional[str] = None
    para_comp: Optional[Apitestjhj] = None
