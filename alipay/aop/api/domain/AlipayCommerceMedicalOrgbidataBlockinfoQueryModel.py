#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrgbidataBlockinfoQueryModel(AlipayModel):
    aggr_day: Optional[str] = None
    block_type: Optional[str] = None
    data_dt: Optional[str] = None
    scc: Optional[str] = None
