#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DataDim import DataDim
from alipay.aop.api.domain.DataEntry import DataEntry
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Datas(AlipayModel):
    data: Optional[List[DataEntry]] = None
    dimension: Optional[List[DataDim]] = None
