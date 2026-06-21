#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BFActivityFundInfo(AlipayModel):
    activity: Optional[str] = None
    aggr_id: Optional[str] = None
    agreement_id: Optional[str] = None
    charge_code: Optional[str] = None
    key: Optional[str] = None
    platform_subsidy_id: Optional[str] = None
    ratio: Optional[str] = None
    seller_rate: Optional[str] = None
    subsidy_mode: Optional[str] = None
    subsidy_user: Optional[str] = None
    term: Optional[str] = None
    type: Optional[str] = None
