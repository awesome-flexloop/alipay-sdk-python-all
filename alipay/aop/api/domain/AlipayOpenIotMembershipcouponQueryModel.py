#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotMembershipcouponQueryModel(AlipayModel):
    application_id: Optional[str] = None
    membership_id: Optional[str] = None
    service_id: Optional[str] = None
    sn: Optional[str] = None
