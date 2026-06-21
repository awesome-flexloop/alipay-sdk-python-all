#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DesignatedDrivingFeeDetail(AlipayModel):
    fee_amount: Optional[str] = None
    fee_desc: Optional[str] = None
    fee_id: Optional[str] = None
    fee_title: Optional[str] = None
