#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CityCountInfo import CityCountInfo
from alipay.aop.api.domain.IndustryCountInfo import IndustryCountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCoOverviewInfo(AlipayModel):
    crn: Optional[str] = None
    industry: Optional[IndustryCountInfo] = None
    inv_amount: Optional[str] = None
    inv_num: Optional[str] = None
    member_num: Optional[str] = None
    member_registered_capital: Optional[str] = None
    name: Optional[str] = None
    province: Optional[CityCountInfo] = None
    root: Optional[str] = None
