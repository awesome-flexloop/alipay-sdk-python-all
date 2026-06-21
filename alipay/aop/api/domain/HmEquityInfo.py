#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HmEquityInfo(AlipayModel):
    activated: Optional[str] = None
    equity_code: Optional[str] = None
    equity_name: Optional[str] = None
    equity_package_code: Optional[str] = None
    equity_type: Optional[str] = None
    residue_quota: Optional[str] = None
    total_quota: Optional[str] = None
    valid_date: Optional[str] = None
    valid_date_end: Optional[str] = None
    valid_date_start: Optional[str] = None
