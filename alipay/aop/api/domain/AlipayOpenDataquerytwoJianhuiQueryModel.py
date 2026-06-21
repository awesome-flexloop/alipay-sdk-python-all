#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FDataJianTestOne import FDataJianTestOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenDataquerytwoJianhuiQueryModel(AlipayModel):
    fzcsone: Optional[FDataJianTestOne] = None
    testone: Optional[str] = None
