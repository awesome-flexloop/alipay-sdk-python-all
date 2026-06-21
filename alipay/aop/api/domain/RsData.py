#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NimitzTable import NimitzTable
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RsData(AlipayModel):
    data: Optional[NimitzTable] = None
    rs_dataset: Optional[str] = None
