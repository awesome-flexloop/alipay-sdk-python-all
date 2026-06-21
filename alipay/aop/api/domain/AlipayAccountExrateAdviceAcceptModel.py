#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdviceVO import AdviceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountExrateAdviceAcceptModel(AlipayModel):
    advice: Optional[AdviceVO] = None
