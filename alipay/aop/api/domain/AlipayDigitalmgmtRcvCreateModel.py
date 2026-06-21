#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RcvCreateDto import RcvCreateDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtRcvCreateModel(AlipayModel):
    rcv_create_dto: Optional[RcvCreateDto] = None
