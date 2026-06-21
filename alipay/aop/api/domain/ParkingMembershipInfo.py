#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParkingMembershipInfo(AlipayModel):
    membership_balance: Optional[str] = None
    membership_type: Optional[str] = None
