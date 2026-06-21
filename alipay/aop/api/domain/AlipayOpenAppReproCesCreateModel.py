#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Gavinmed import Gavinmed
from alipay.aop.api.domain.GavintestNewLeveaOne import GavintestNewLeveaOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppReproCesCreateModel(AlipayModel):
    comp: Optional[List[GavintestNewLeveaOne]] = None
    nam: Optional[Gavinmed] = None
    str: Optional[str] = None
