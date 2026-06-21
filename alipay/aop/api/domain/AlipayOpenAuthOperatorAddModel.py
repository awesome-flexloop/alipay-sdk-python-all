#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperatorAddVO import OperatorAddVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthOperatorAddModel(AlipayModel):
    operator_add_vo: Optional[OperatorAddVO] = None
