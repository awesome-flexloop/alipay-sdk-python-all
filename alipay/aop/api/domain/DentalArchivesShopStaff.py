#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DentalArchivesShopStaff(AlipayModel):
    alipay_logon_id: Optional[str] = None
    open_id: Optional[str] = None
    role: Optional[str] = None
    staff_name: Optional[str] = None
    staff_user_id: Optional[str] = None
